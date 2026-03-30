"""
Odoo Community Integration - Gold Tier Feature

Self-hosted accounting system for your AI Employee.
Uses Odoo's JSON-RPC API for invoice creation, payment tracking, and revenue reporting.

Deploy locally with Docker or on cloud VM.
"""

import os
import sys
import json
import logging
import requests
from pathlib import Path
from datetime import datetime, timedelta
from typing import Dict, List, Optional, Tuple


class OdooIntegration:
    """
    Odoo Community integration for AI Employee.
    
    Features:
    - Create invoices
    - Track payments
    - Generate revenue reports
    - Manage clients/vendors
    - Financial reporting
    """

    def __init__(self, vault_path: str, odoo_url: str = None,
                 odoo_db: str = None, odoo_username: str = None,
                 odoo_password: str = None):
        """
        Initialize Odoo Integration.

        Args:
            vault_path: Path to AI Employee vault
            odoo_url: Odoo instance URL (e.g., http://localhost:8069)
            odoo_db: Odoo database name
            odoo_username: Odoo username
            odoo_password: Odoo password/API key
        """
        self.vault_path = Path(vault_path)
        self.odoo_url = odoo_url
        self.odoo_db = odoo_db
        self.odoo_username = odoo_username
        self.odoo_password = odoo_password

        # Paths
        self.logs_dir = self.vault_path / 'Logs'
        self.accounting_dir = self.vault_path / 'Accounting'
        self.pending_approval = self.vault_path / 'Pending_Approval'
        self.done_accounting = self.vault_path / 'Done' / 'accounting'
        self.briefings = self.vault_path / 'Briefings'

        # Ensure directories exist
        for dir_path in [self.logs_dir, self.accounting_dir, 
                         self.pending_approval, self.done_accounting, self.briefings]:
            dir_path.mkdir(parents=True, exist_ok=True)

        # Setup logging
        self._setup_logging()

        # Odoo session
        self.session_id = None
        self.uid = None  # User ID
        self._session = requests.Session()  # Maintain cookies across requests

        # Load credentials
        self._load_credentials()

        # Connect to Odoo
        if self.odoo_url:
            self._connect()

    def _setup_logging(self):
        """Setup logging."""
        log_file = self.logs_dir / 'odoo_integration.log'

        self.logger = logging.getLogger('OdooIntegration')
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

    def _load_credentials(self):
        """Load Odoo credentials from .env or config file."""
        # Try .env file first
        env_file = self.vault_path.parent / '.env'
        if env_file.exists():
            content = env_file.read_text()
            for line in content.split('\n'):
                if '=' in line:
                    key, value = line.split('=', 1)
                    if key.strip() == 'ODOO_URL':
                        self.odoo_url = value.strip()
                    elif key.strip() == 'ODOO_DB':
                        self.odoo_db = value.strip()
                    elif key.strip() == 'ODOO_USERNAME':
                        self.odoo_username = value.strip()
                    elif key.strip() == 'ODOO_PASSWORD':
                        self.odoo_password = value.strip()

        # Try config file
        config_file = self.vault_path.parent / 'credentials' / 'odoo_config.json'
        if config_file.exists():
            config = json.loads(config_file.read_text())
            self.odoo_url = config.get('url', self.odoo_url)
            self.odoo_db = config.get('database', self.odoo_db)
            self.odoo_username = config.get('username', self.odoo_username)
            self.odoo_password = config.get('password', self.odoo_password)

        if self.odoo_url:
            self.logger.info(f"Loaded Odoo credentials: {self.odoo_url}")
        else:
            self.logger.warning("Odoo credentials not found - will run in demo mode")

    def _connect(self) -> bool:
        """
        Connect to Odoo via JSON-RPC.

        Returns:
            True if connection successful
        """
        try:
            # Common authentication endpoint
            url = f"{self.odoo_url}/web/session/authenticate"

            payload = {
                "jsonrpc": "2.0",
                "method": "call",
                "params": {
                    "db": self.odoo_db,
                    "login": self.odoo_username,
                    "password": self.odoo_password,
                    "context": {}
                },
                "id": 1
            }

            response = self._session.post(url, json=payload, timeout=10)
            response.raise_for_status()

            result = response.json()

            if result.get('result', {}).get('uid'):
                self.uid = result['result']['uid']
                self.session_id = result.get('id')
                self.logger.info(f"Connected to Odoo as user ID: {self.uid}")
                return True
            else:
                self.logger.error("Odoo authentication failed")
                return False

        except Exception as e:
            self.logger.error(f"Odoo connection error: {e}")
            return False

    def _execute(self, model: str, method: str, args: List = None,
                 kwargs: Dict = None) -> Optional[Dict]:
        """
        Execute Odoo model method via JSON-RPC.

        Args:
            model: Odoo model name (e.g., 'account.move')
            method: Method to call (e.g., 'create')
            args: Positional arguments
            kwargs: Keyword arguments

        Returns:
            Method result or None
        """
        if not self.uid:
            self.logger.error("Not connected to Odoo")
            return None

        try:
            url = f"{self.odoo_url}/web/dataset/call_kw"

            payload = {
                "jsonrpc": "2.0",
                "method": "call",
                "params": {
                    "model": model,
                    "method": method,
                    "args": args or [],
                    "kwargs": kwargs or {}
                },
                "id": self.session_id
            }

            response = self._session.post(url, json=payload, timeout=30)
            response.raise_for_status()

            result = response.json()

            # Check for session expired error
            if 'error' in result and 'Session expired' in str(result['error']):
                self.logger.info("Session expired, re-authenticating...")
                if self._connect():
                    # Retry the request
                    payload['id'] = self.session_id
                    response = self._session.post(url, json=payload, timeout=30)
                    response.raise_for_status()
                    result = response.json()

            if 'result' in result:
                return result['result']
            else:
                self.logger.error(f"Odoo method {method} failed: {result}")
                return None

        except Exception as e:
            self.logger.error(f"Odoo execution error: {e}")
            return None

    def create_invoice(self, partner_name: str, partner_email: str,
                      amount: float, description: str,
                      due_days: int = 30) -> Optional[Dict]:
        """
        Create invoice in Odoo.

        Args:
            partner_name: Client name
            partner_email: Client email
            amount: Invoice amount
            description: Invoice description
            due_days: Payment due in days (default: 30)

        Returns:
            Invoice data or None
        """
        try:
            self.logger.info(f"Creating invoice for {partner_name}: ${amount}")

            # Step 1: Find or create partner (client)
            # Use proper domain format for Odoo 19
            partner = self._execute(
                'res.partner',
                'search_read',
                [[['email', '=', partner_email]]],
                {'fields': ['id', 'name'], 'limit': 1}
            )

            partner_id = None
            if not partner:
                # Create new partner - use display_name instead of name
                partner_id = self._execute(
                    'res.partner',
                    'create',
                    [],
                    {
                        'display_name': partner_name,
                        'email': partner_email,
                        'customer_rank': 1
                    }
                )
                if partner_id:
                    partner = [{'id': partner_id, 'name': partner_name}]
                    self.logger.info(f"Created new partner: {partner_name}")
            else:
                partner_id = partner[0]['id']

            if not partner_id:
                self.logger.error("Failed to create/find partner")
                return None

            # Step 2: Create invoice
            # Use invoice_type instead of move_type for Odoo 19
            invoice_data = {
                'invoice_type': 'out_invoice',  # Customer invoice
                'partner_id': partner_id,
                'invoice_date': datetime.now().strftime('%Y-%m-%d'),
                'invoice_date_due': (datetime.now() + timedelta(days=due_days)).strftime('%Y-%m-%d'),
                'invoice_line_ids': [(0, 0, {
                    'name': description,
                    'quantity': 1,
                    'price_unit': amount,
                })]
            }

            invoice_id = self._execute(
                'account.move',
                'create',
                [],
                invoice_data
            )

            if invoice_id:
                # Get invoice number
                invoice = self._execute(
                    'account.move',
                    'search_read',
                    [[['id', '=', invoice_id]]],
                    {'fields': ['name', 'amount_total', 'state'], 'limit': 1}
                )

                invoice_data = {
                    'id': invoice_id,
                    'number': invoice[0]['name'] if invoice else f"INV/{datetime.now().strftime('%Y%m%d')}",
                    'amount': amount,
                    'partner': partner_name,
                    'state': 'draft'
                }

                self.logger.info(f"Created invoice {invoice_data['number']} for ${amount}")
                return invoice_data
            else:
                self.logger.error("Failed to create invoice")
                return None

        except Exception as e:
            self.logger.error(f"Error creating invoice: {e}")
            return None

    def mark_invoice_paid(self, invoice_id: int, amount: float = None) -> bool:
        """
        Mark invoice as paid.

        Args:
            invoice_id: Odoo invoice ID
            amount: Payment amount (optional, defaults to invoice total)

        Returns:
            True if successful
        """
        try:
            self.logger.info(f"Marking invoice {invoice_id} as paid")

            # Create payment
            payment_data = {
                'payment_type': 'inbound',  # Receive money
                'payment_method_line_id': 1,  # Bank transfer
                'partner_type': 'customer',
                'partner_id': self._execute(
                    'account.move',
                    'read',
                    [invoice_id],
                    ['partner_id']
                )[0].get('partner_id'),
                'amount': amount or 0,
            }

            payment_id = self._execute(
                'account.payment',
                'create',
                [],
                payment_data
            )

            if payment_id:
                # Register payment
                self._execute(
                    'account.payment',
                    'action_post',
                    [payment_id]
                )

                self.logger.info(f"Payment registered for invoice {invoice_id}")
                return True
            else:
                return False

        except Exception as e:
            self.logger.error(f"Error marking invoice paid: {e}")
            return False

    def get_revenue_this_month(self) -> Dict:
        """
        Get revenue for current month.

        Returns:
            Revenue data dictionary
        """
        try:
            # Get first and last day of current month
            today = datetime.now()
            first_day = today.replace(day=1)
            last_day = (first_day + timedelta(days=32)).replace(day=1) - timedelta(days=1)

            # Search for paid invoices
            invoices = self._execute(
                'account.move',
                'search_read',
                [
                    ['move_type', '=', 'out_invoice'],
                    ['state', '=', 'posted'],
                    ['invoice_date', '>=', first_day.strftime('%Y-%m-%d')],
                    ['invoice_date', '<=', last_day.strftime('%Y-%m-%d')]
                ],
                {'fields': ['name', 'amount_total', 'invoice_date']}
            )

            total_revenue = sum(inv.get('amount_total', 0) for inv in invoices) if invoices else 0

            return {
                'period': first_day.strftime('%B %Y'),
                'total_revenue': total_revenue,
                'invoice_count': len(invoices) if invoices else 0,
                'invoices': invoices or []
            }

        except Exception as e:
            self.logger.error(f"Error getting revenue: {e}")
            return {
                'period': datetime.now().strftime('%B %Y'),
                'total_revenue': 0,
                'invoice_count': 0,
                'invoices': [],
                'error': str(e)
            }

    def get_outstanding_invoices(self) -> List[Dict]:
        """
        Get list of outstanding (unpaid) invoices.

        Returns:
            List of outstanding invoices
        """
        try:
            invoices = self._execute(
                'account.move',
                'search_read',
                [
                    ['move_type', '=', 'out_invoice'],
                    ['state', '=', 'posted'],
                    ['payment_state', '=', 'not_paid']
                ],
                {'fields': ['name', 'partner_id', 'amount_total', 'invoice_date_due']}
            )

            return invoices or []

        except Exception as e:
            self.logger.error(f"Error getting outstanding invoices: {e}")
            return []

    def create_approval_file(self, invoice_data: Dict) -> Optional[Path]:
        """
        Create approval file for invoice.

        Args:
            invoice_data: Invoice information

        Returns:
            Path to approval file
        """
        try:
            timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
            filepath = self.pending_approval / f"INVOICE_{timestamp}.md"

            content = f"""---
type: accounting_invoice
action: create_invoice
partner: {invoice_data.get('partner', 'Unknown')}
amount: ${invoice_data.get('amount', 0):.2f}
description: {invoice_data.get('description', '')}
due_days: 30
created: {datetime.now().isoformat()}
status: pending_approval
---

## Invoice Details

- **Client:** {invoice_data.get('partner', 'Unknown')}
- **Amount:** ${invoice_data.get('amount', 0):.2f}
- **Description:** {invoice_data.get('description', '')}
- **Due:** 30 days

## To Approve

Move this file to /Approved folder to create invoice in Odoo.

## To Reject

Move this file to /Rejected folder.
"""

            filepath.write_text(content, encoding='utf-8')
            self.logger.info(f"Created invoice approval file: {filepath.name}")

            return filepath

        except Exception as e:
            self.logger.error(f"Error creating approval file: {e}")
            return None

    def generate_revenue_report(self, months: int = 3) -> Optional[Path]:
        """
        Generate revenue report.

        Args:
            months: Number of months to include

        Returns:
            Path to report file
        """
        try:
            # Get current month revenue
            current_month = self.get_revenue_this_month()

            report = f"""---
generated: {datetime.now().isoformat()}
period: Last {months} month(s)
---

# Revenue Report

## Current Month ({current_month['period']})

| Metric | Value |
|--------|-------|
| Total Revenue | ${current_month['total_revenue']:,.2f} |
| Invoices | {current_month['invoice_count']} |

## Recent Invoices

"""

            for invoice in current_month.get('invoices', [])[:10]:
                report += f"- {invoice.get('name')}: ${invoice.get('amount_total', 0):,.2f} ({invoice.get('invoice_date')})\n"

            # Get outstanding invoices
            outstanding = self.get_outstanding_invoices()
            if outstanding:
                report += f"\n## Outstanding Invoices ({len(outstanding)})\n\n"
                for inv in outstanding[:10]:
                    report += f"- {inv.get('name')}: ${inv.get('amount_total', 0):,.2f} (Due: {inv.get('invoice_date_due')})\n"

            report += f"""

---
*Generated by AI Employee Odoo Integration*
"""

            report_file = self.briefings / f"revenue_report_{datetime.now().strftime('%Y%m%d')}.md"
            report_file.write_text(report, encoding='utf-8')

            self.logger.info(f"Generated revenue report: {report_file.name}")
            return report_file

        except Exception as e:
            self.logger.error(f"Error generating revenue report: {e}")
            return None

    def test_connection(self) -> bool:
        """Test Odoo connection."""
        if not self.odoo_url:
            self.logger.warning("No Odoo URL configured")
            return False

        self.logger.info(f"Testing connection to {self.odoo_url}")
        return self._connect()


def main():
    """Main entry point."""
    import argparse

    parser = argparse.ArgumentParser(description='Odoo Community Integration')
    parser.add_argument('--vault', default=str(Path(__file__).parent.parent),
                       help='Path to vault folder')
    parser.add_argument('--url', type=str, help='Odoo URL')
    parser.add_argument('--db', type=str, help='Odoo database')
    parser.add_argument('--username', type=str, help='Odoo username')
    parser.add_argument('--password', type=str, help='Odoo password')
    parser.add_argument('--test-connection', action='store_true',
                       help='Test Odoo connection')
    parser.add_argument('--create-invoice', nargs=3, metavar=('NAME', 'EMAIL', 'AMOUNT'),
                       help='Create invoice (name email amount)')
    parser.add_argument('--revenue-report', action='store_true',
                       help='Generate revenue report')
    parser.add_argument('--outstanding', action='store_true',
                       help='List outstanding invoices')

    args = parser.parse_args()

    # Create integration
    odoo = OdooIntegration(
        vault_path=args.vault,
        odoo_url=args.url,
        odoo_db=args.db,
        odoo_username=args.username,
        odoo_password=args.password
    )

    if args.test_connection:
        print("Testing Odoo connection...")
        if odoo.test_connection():
            print("✅ Connected to Odoo!")
        else:
            print("❌ Connection failed")
            print("\nNote: Odoo not configured - will run in demo mode")
            print("To configure:")
            print("1. Deploy Odoo: docker run -d -p 8069:8069 odoo:19.0")
            print("2. Create credentials/odoo_config.json")

    elif args.create_invoice:
        name, email, amount = args.create_invoice
        print(f"Creating invoice for {name}: ${amount}...")
        invoice = odoo.create_invoice(name, email, float(amount), "Services rendered")
        if invoice:
            print(f"✅ Invoice created: {invoice['number']}")
        else:
            print("❌ Failed to create invoice")

    elif args.revenue_report:
        print("Generating revenue report...")
        report = odoo.generate_revenue_report()
        if report:
            print(f"✅ Report generated: {report}")
        else:
            print("❌ Failed to generate report")

    elif args.outstanding:
        print("Outstanding invoices:")
        invoices = odoo.get_outstanding_invoices()
        if invoices:
            for inv in invoices:
                print(f"  - {inv['name']}: ${inv['amount_total']:,.2f} (Due: {inv['invoice_date_due']})")
        else:
            print("  No outstanding invoices")

    else:
        print("Odoo Community Integration - Gold Tier Feature")
        print("\nOptions:")
        print("  --test-connection              Test Odoo connection")
        print("  --create-invoice NAME EMAIL AMOUNT")
        print("                                 Create invoice")
        print("  --revenue-report               Generate revenue report")
        print("  --outstanding                  List outstanding invoices")
        print("\nDeploy Odoo:")
        print("  docker run -d -p 8069:8069 --name odoo odoo:19.0")


if __name__ == '__main__':
    main()
