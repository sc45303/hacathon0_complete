"""
Error Recovery and Graceful Degradation - Gold Tier Feature

Handles failures gracefully with:
- Exponential backoff retry logic
- Circuit breaker pattern
- Queue-based recovery
- Degraded mode operation
"""

import os
import sys
import time
import json
import logging
import random
from pathlib import Path
from datetime import datetime, timedelta
from typing import Dict, List, Optional, Callable, Any
from functools import wraps
import traceback


class TransientError(Exception):
    """Transient error that may succeed on retry."""
    pass


class PermanentError(Exception):
    """Permanent error that will not succeed on retry."""
    pass


class CircuitBreakerOpen(Exception):
    """Circuit breaker is open - service unavailable."""
    pass


class ErrorRecoveryHandler:
    """
    Error recovery with exponential backoff and circuit breaker.
    """

    def __init__(self, vault_path: str,
                 max_retries: int = 3,
                 base_delay: float = 1.0,
                 max_delay: float = 60.0,
                 exponential_base: float = 2.0,
                 jitter: bool = True):
        """
        Initialize error recovery handler.

        Args:
            vault_path: Path to AI Employee vault
            max_retries: Maximum retry attempts
            base_delay: Base delay between retries (seconds)
            max_delay: Maximum delay between retries
            exponential_base: Base for exponential backoff
            jitter: Add randomness to delay
        """
        self.vault_path = Path(vault_path)
        self.max_retries = max_retries
        self.base_delay = base_delay
        self.max_delay = max_delay
        self.exponential_base = exponential_base
        self.jitter = jitter

        # Paths
        self.logs_dir = self.vault_path / 'Logs'
        self.queue_dir = self.vault_path / 'Queue'
        self.failed_dir = self.vault_path / 'Failed'

        # Ensure directories exist
        for dir_path in [self.logs_dir, self.queue_dir, self.failed_dir]:
            dir_path.mkdir(parents=True, exist_ok=True)

        # Setup logging
        self._setup_logging()

        # Circuit breaker state
        self.circuit_breakers: Dict[str, Dict] = {}

    def _setup_logging(self):
        """Setup logging."""
        log_file = self.logs_dir / 'error_recovery.log'

        self.logger = logging.getLogger('ErrorRecovery')
        self.logger.setLevel(logging.INFO)

        if not self.logger.handlers:
            fh = logging.FileHandler(log_file)
            fh.setLevel(logging.INFO)
            ch = logging.StreamHandler()
            ch.setLevel(logging.INFO)
            formatter = logging.Formatter('%(asctime)s - %(name)s - %(levelname)s - %(message)s')
            fh.setFormatter(formatter)
            ch.setFormatter(formatter)
            self.logger.addHandler(fh)
            self.logger.addHandler(ch)

    def calculate_delay(self, attempt: int) -> float:
        """
        Calculate delay for retry attempt.

        Args:
            attempt: Current attempt number (0-indexed)

        Returns:
            Delay in seconds
        """
        # Exponential backoff
        delay = self.base_delay * (self.exponential_base ** attempt)

        # Cap at max delay
        delay = min(delay, self.max_delay)

        # Add jitter (±25%)
        if self.jitter:
            jitter_range = delay * 0.25
            delay += random.uniform(-jitter_range, jitter_range)

        return max(0, delay)

    def with_retry(self, func: Callable = None, max_retries: int = None,
                   retryable_exceptions: tuple = None):
        """
        Decorator for adding retry logic to functions.

        Args:
            func: Function to decorate
            max_retries: Override max retries
            retryable_exceptions: Tuple of exceptions that trigger retry

        Returns:
            Decorated function
        """
        if func is None:
            return lambda f: self.with_retry(f, max_retries, retryable_exceptions)

        actual_max_retries = max_retries if max_retries is not None else self.max_retries
        actual_exceptions = retryable_exceptions or (TransientError, Exception)

        @wraps(func)
        def wrapper(*args, **kwargs):
            last_exception = None

            for attempt in range(actual_max_retries + 1):
                try:
                    return func(*args, **kwargs)

                except actual_exceptions as e:
                    last_exception = e

                    if attempt == actual_max_retries:
                        self.logger.error(f"{func.__name__} failed after {actual_max_retries} retries")
                        raise

                    # Check if error is retryable
                    if isinstance(e, PermanentError):
                        self.logger.warning(f"{func.__name__} failed with permanent error: {e}")
                        raise

                    # Calculate delay
                    delay = self.calculate_delay(attempt)

                    self.logger.warning(
                        f"{func.__name__} failed (attempt {attempt + 1}/{actual_max_retries + 1}), "
                        f"retrying in {delay:.1f}s: {e}"
                    )

                    time.sleep(delay)

                except Exception as e:
                    # Unexpected error
                    self.logger.error(f"{func.__name__} failed with unexpected error: {e}")
                    last_exception = e

                    if attempt == actual_max_retries:
                        raise
                    delay = self.calculate_delay(attempt)
                    time.sleep(delay)

            # Should not reach here, but just in case
            if last_exception:
                raise last_exception

        return wrapper

    def circuit_breaker(self, service_name: str,
                       failure_threshold: int = 5,
                       recovery_timeout: int = 60):
        """
        Circuit breaker decorator for service calls.

        Args:
            service_name: Name of service (e.g., 'gmail_api')
            failure_threshold: Failures before opening circuit
            recovery_timeout: Seconds before attempting recovery

        Returns:
            Decorated function
        """
        def decorator(func: Callable):
            @wraps(func)
            def wrapper(*args, **kwargs):
                # Initialize circuit breaker if needed
                if service_name not in self.circuit_breakers:
                    self.circuit_breakers[service_name] = {
                        'state': 'CLOSED',  # CLOSED, OPEN, HALF_OPEN
                        'failures': 0,
                        'last_failure': None,
                        'opened_at': None
                    }

                cb = self.circuit_breakers[service_name]

                # Check if circuit is open
                if cb['state'] == 'OPEN':
                    # Check if recovery timeout has passed
                    if cb['opened_at']:
                        elapsed = (datetime.now() - cb['opened_at']).total_seconds()
                        if elapsed >= recovery_timeout:
                            self.logger.info(f"Circuit breaker {service_name} entering HALF_OPEN state")
                            cb['state'] = 'HALF_OPEN'
                        else:
                            raise CircuitBreakerOpen(
                                f"Circuit breaker {service_name} is OPEN, "
                                f"try again in {recovery_timeout - elapsed:.0f}s"
                            )

                # Try to execute
                try:
                    result = func(*args, **kwargs)

                    # Success - reset circuit breaker
                    if cb['state'] == 'HALF_OPEN':
                        self.logger.info(f"Circuit breaker {service_name} recovered, entering CLOSED state")
                        cb['state'] = 'CLOSED'
                        cb['failures'] = 0

                    return result

                except Exception as e:
                    # Failure - increment counter
                    cb['failures'] += 1
                    cb['last_failure'] = datetime.now()

                    if cb['failures'] >= failure_threshold:
                        self.logger.warning(
                            f"Circuit breaker {service_name} OPENED after {cb['failures']} failures"
                        )
                        cb['state'] = 'OPEN'
                        cb['opened_at'] = datetime.now()

                    raise

            return wrapper
        return decorator

    def queue_for_retry(self, action_type: str, action_data: Dict,
                       error_message: str, max_queue_age_hours: int = 24):
        """
        Queue failed action for later retry.

        Args:
            action_type: Type of action (email, social, etc.)
            action_data: Action parameters
            error_message: Error that caused failure
            max_queue_age_hours: How long to keep queued items
        """
        try:
            timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
            queue_file = self.queue_dir / f"{action_type}_{timestamp}.json"

            queue_data = {
                'action_type': action_type,
                'action_data': action_data,
                'error_message': error_message,
                'queued_at': datetime.now().isoformat(),
                'retry_count': 0,
                'max_retries': self.max_retries
            }

            queue_file.write_text(json.dumps(queue_data, indent=2))
            self.logger.info(f"Queued {action_type} for retry: {queue_file.name}")

            # Clean old queue items
            self._clean_old_queue_items(max_queue_age_hours)

        except Exception as e:
            self.logger.error(f"Failed to queue action for retry: {e}")

    def _clean_old_queue_items(self, max_age_hours: int):
        """Remove queue items older than max age."""
        try:
            cutoff = datetime.now() - timedelta(hours=max_age_hours)

            for queue_file in self.queue_dir.glob('*.json'):
                mtime = datetime.fromtimestamp(queue_file.stat().st_mtime)
                if mtime < cutoff:
                    # Move to failed directory
                    failed_file = self.failed_dir / queue_file.name
                    queue_file.rename(failed_file)
                    self.logger.info(f"Moved old queue item to failed: {queue_file.name}")

        except Exception as e:
            self.logger.error(f"Error cleaning queue: {e}")

    def process_queue(self, action_handlers: Dict[str, Callable] = None):
        """
        Process queued actions.

        Args:
            action_handlers: Dict mapping action_type to handler function
        """
        if not action_handlers:
            self.logger.warning("No action handlers provided")
            return

        queue_files = list(self.queue_dir.glob('*.json'))
        self.logger.info(f"Processing {len(queue_files)} queued actions")

        for queue_file in queue_files:
            try:
                queue_data = json.loads(queue_file.read_text())

                action_type = queue_data['action_type']
                action_data = queue_data['action_data']
                retry_count = queue_data['retry_count']

                # Check if max retries exceeded
                if retry_count >= queue_data.get('max_retries', self.max_retries):
                    self.logger.warning(f"Max retries exceeded for {action_type}, moving to failed")
                    failed_file = self.failed_dir / queue_file.name
                    queue_file.rename(failed_file)
                    continue

                # Get handler
                handler = action_handlers.get(action_type)
                if not handler:
                    self.logger.warning(f"No handler for action type: {action_type}")
                    continue

                # Try to execute
                try:
                    self.logger.info(f"Processing queued {action_type} (retry {retry_count + 1})")
                    handler(action_data)

                    # Success - remove from queue
                    queue_file.unlink()
                    self.logger.info(f"Successfully processed queued {action_type}")

                except Exception as e:
                    # Update retry count
                    queue_data['retry_count'] = retry_count + 1
                    queue_data['last_error'] = str(e)
                    queue_file.write_text(json.dumps(queue_data, indent=2))
                    self.logger.warning(f"Queued {action_type} failed again: {e}")

            except Exception as e:
                self.logger.error(f"Error processing queue file {queue_file.name}: {e}")

    def graceful_degradation(self, service_name: str,
                            fallback_function: Callable = None,
                            default_value: Any = None):
        """
        Execute with graceful degradation on failure.

        Args:
            service_name: Name of service
            fallback_function: Fallback function if service fails
            default_value: Default value to return if all fails

        Returns:
            Decorator function
        """
        def decorator(func: Callable):
            @wraps(func)
            def wrapper(*args, **kwargs):
                try:
                    return func(*args, **kwargs)

                except Exception as e:
                    self.logger.warning(
                        f"{service_name} failed, attempting graceful degradation: {e}"
                    )

                    # Try fallback function
                    if fallback_function:
                        try:
                            return fallback_function(*args, **kwargs)
                        except Exception as fallback_error:
                            self.logger.error(f"Fallback also failed: {fallback_error}")

                    # Return default value
                    if default_value is not None:
                        self.logger.info(f"Returning default value for {service_name}")
                        return default_value

                    # Re-raise if no fallback available
                    raise

            return wrapper
        return decorator

    def create_recovery_report(self) -> Path:
        """
        Create error recovery status report.

        Returns:
            Path to report file
        """
        try:
            # Count queue items
            queue_count = len(list(self.queue_dir.glob('*.json')))
            failed_count = len(list(self.failed_dir.glob('*.json')))

            # Get circuit breaker states
            circuit_states = {}
            for name, cb in self.circuit_breakers.items():
                circuit_states[name] = cb['state']

            report = f"""---
generated: {datetime.now().isoformat()}
queued_actions: {queue_count}
failed_actions: {failed_count}
---

# Error Recovery Status Report

## Queue Status

- **Queued Actions:** {queue_count}
- **Failed Actions:** {failed_count}

## Circuit Breaker States

"""

            if circuit_states:
                report += "| Service | State |\n"
                report += "|---------|-------|\n"
                for name, state in circuit_states.items():
                    state_icon = {'CLOSED': '🟢', 'OPEN': '🔴', 'HALF_OPEN': '🟡'}.get(state, '⚪')
                    report += f"| {name} | {state_icon} {state} |\n"
            else:
                report += "No circuit breakers active\n"

            report += f"""
## Recent Failures

"""

            # List recent failed items
            failed_files = sorted(self.failed_dir.glob('*.json'), key=lambda f: f.stat().st_mtime, reverse=True)[:5]
            if failed_files:
                for ff in failed_files:
                    report += f"- {ff.name}\n"
            else:
                report += "No recent failures\n"

            report += f"""
## Recommendations

"""

            if queue_count > 10:
                report += "⚠️ High queue count - consider manual intervention\n"
            if failed_count > 5:
                report += "⚠️ Multiple failures detected - review error logs\n"

            open_circuits = [name for name, cb in self.circuit_breakers.items() if cb['state'] == 'OPEN']
            if open_circuits:
                report += f"🔴 Circuit breakers open: {', '.join(open_circuits)}\n"

            if queue_count == 0 and failed_count == 0 and not open_circuits:
                report += "✅ All systems operating normally\n"

            report += f"""
---
*Generated by Error Recovery Handler*
"""

            report_file = self.logs_dir / f"recovery_report_{datetime.now().strftime('%Y%m%d_%H%M%S')}.md"
            report_file.write_text(report, encoding='utf-8')

            return report_file

        except Exception as e:
            self.logger.error(f"Error creating recovery report: {e}")
            return None


# Convenience decorator instances
retry_handler = None  # Will be initialized on first use


def retry(max_retries: int = 3, base_delay: float = 1.0):
    """Convenience retry decorator."""
    global retry_handler
    if retry_handler is None:
        retry_handler = ErrorRecoveryHandler(vault_path=Path.cwd())
    return retry_handler.with_retry(max_retries=max_retries)


def circuit_breaker(service_name: str, failure_threshold: int = 5):
    """Convenience circuit breaker decorator."""
    global retry_handler
    if retry_handler is None:
        retry_handler = ErrorRecoveryHandler(vault_path=Path.cwd())
    return retry_handler.circuit_breaker(service_name, failure_threshold=failure_threshold)


def main():
    """Main entry point - demonstrate error recovery features."""
    import argparse

    parser = argparse.ArgumentParser(description='Error Recovery Handler')
    parser.add_argument('--vault', default=str(Path(__file__).parent.parent),
                       help='Path to vault folder')
    parser.add_argument('--test-retry', action='store_true',
                       help='Test retry logic')
    parser.add_argument('--test-circuit-breaker', action='store_true',
                       help='Test circuit breaker')
    parser.add_argument('--process-queue', action='store_true',
                       help='Process queued actions')
    parser.add_argument('--report', action='store_true',
                       help='Generate recovery report')

    args = parser.parse_args()

    # Create handler
    handler = ErrorRecoveryHandler(vault_path=args.vault)

    if args.test_retry:
        print("Testing retry logic...")

        attempt_count = 0

        @handler.with_retry(max_retries=3)
        def flaky_function():
            nonlocal attempt_count
            attempt_count += 1
            if attempt_count < 3:
                raise TransientError(f"Simulated failure (attempt {attempt_count})")
            return "Success!"

        try:
            result = flaky_function()
            print(f"✅ Success after {attempt_count} attempts: {result}")
        except Exception as e:
            print(f"❌ Failed: {e}")

    elif args.test_circuit_breaker:
        print("Testing circuit breaker...")

        @handler.circuit_breaker('test_service', failure_threshold=3)
        def failing_service():
            raise Exception("Service unavailable")

        try:
            for i in range(5):
                try:
                    failing_service()
                except CircuitBreakerOpen as e:
                    print(f"✅ Circuit breaker opened: {e}")
                    break
                except Exception as e:
                    print(f"Attempt {i + 1} failed: {e}")
                time.sleep(0.5)
        except Exception as e:
            print(f"Error: {e}")

    elif args.process_queue:
        print("Processing queue...")
        handler.process_queue()

    elif args.report:
        print("Generating recovery report...")
        report = handler.create_recovery_report()
        if report:
            print(f"✅ Report generated: {report}")
            print("\nPreview:")
            print(report.read_text()[:1000])

    else:
        print("Error Recovery Handler - Gold Tier Feature")
        print("\nOptions:")
        print("  --test-retry           Test retry logic")
        print("  --test-circuit-breaker Test circuit breaker")
        print("  --process-queue        Process queued actions")
        print("  --report               Generate recovery report")


if __name__ == '__main__':
    main()
