/**
 * Email MCP Server - Gmail Integration
 * Provides email capabilities via Model Context Protocol
 */

const { McpServer } = require('@modelcontextprotocol/sdk/server/mcp.js');
const { StdioServerTransport } = require('@modelcontextprotocol/sdk/server/stdio.js');
const { google } = require('googleapis');
const fs = require('fs');
const path = require('path');
const { authenticate } = require('@google-cloud/local-auth');

class EmailMcpServer {
    constructor() {
        this.service = null;
        this.vaultPath = path.join(__dirname, '..', '..');
        this.credentialsPath = path.join(this.vaultPath, 'credentials');
    }

    async authenticate() {
        try {
            const credentialsPath = path.join(this.credentialsPath, 'gmail_credentials.json');
            
            if (!fs.existsSync(credentialsPath)) {
                console.error('Gmail credentials not found. Please ensure gmail_credentials.json exists in credentials folder.');
                return false;
            }

            // Load existing token or create new one
            const tokenPath = path.join(this.credentialsPath, 'gmail_token.json');
            let creds = null;

            if (fs.existsSync(tokenPath)) {
                const tokenData = JSON.parse(fs.readFileSync(tokenPath, 'utf-8'));
                creds = new google.auth.OAuth2(
                    tokenData.client_id,
                    tokenData.client_secret,
                    tokenData.redirect_uris[0]
                );
                creds.setCredentials(tokenData);
            } else {
                // Need to authenticate
                console.log('No Gmail token found. Please authenticate...');
                creds = await authenticate({
                    keyfilePath: credentialsPath,
                    scopes: [
                        'https://www.googleapis.com/auth/gmail.send',
                        'https://www.googleapis.com/auth/gmail.compose',
                        'https://www.googleapis.com/auth/gmail.readonly',
                        'https://www.googleapis.com/auth/gmail.modify'
                    ]
                });

                // Save token
                fs.writeFileSync(tokenPath, JSON.stringify(creds.credentials));
                console.log('Gmail token saved.');
            }

            // Check if token needs refresh
            if (creds.credentials.expired && creds.credentials.refresh_token) {
                try {
                    await creds.refreshAccessToken();
                    fs.writeFileSync(tokenPath, JSON.stringify(creds.credentials));
                    console.log('Gmail token refreshed.');
                } catch (err) {
                    console.error('Token refresh failed:', err.message);
                    return false;
                }
            }

            this.service = google.gmail({ version: 'v1', auth: creds });
            console.log('Gmail API service initialized.');
            return true;
        } catch (error) {
            console.error('Authentication error:', error.message);
            return false;
        }
    }

    async sendEmail(to, subject, body, inReplyTo = null) {
        try {
            if (!this.service) {
                throw new Error('Gmail service not initialized. Call authenticate() first.');
            }

            // Create email message
            const email = this.createEmail(to, subject, body, inReplyTo);

            // Send email
            const response = await this.service.users.messages.send({
                userId: 'me',
                requestBody: email
            });

            console.log(`Email sent successfully. Message ID: ${response.data.id}`);
            
            return {
                success: true,
                messageId: response.data.id,
                threadId: response.data.threadId,
                status: 'sent'
            };
        } catch (error) {
            console.error('Error sending email:', error.message);
            return {
                success: false,
                error: error.message
            };
        }
    }

    async draftEmail(to, subject, body, inReplyTo = null) {
        try {
            if (!this.service) {
                throw new Error('Gmail service not initialized. Call authenticate() first.');
            }

            // Create email message
            const email = this.createEmail(to, subject, body, inReplyTo);

            // Create draft
            const response = await this.service.users.drafts.create({
                userId: 'me',
                requestBody: {
                    message: email
                }
            });

            console.log(`Draft created successfully. Draft ID: ${response.data.id}`);
            
            return {
                success: true,
                draftId: response.data.id,
                messageId: response.data.message.id,
                status: 'draft'
            };
        } catch (error) {
            console.error('Error creating draft:', error.message);
            return {
                success: false,
                error: error.message
            };
        }
    }

    createEmail(to, subject, body, inReplyTo = null) {
        // Create email headers
        let headers = [
            `To: ${to}`,
            `Subject: ${subject}`,
            'Content-Type: text/plain; charset="utf-8"',
            'MIME-Version: 1.0'
        ];

        // Add In-Reply-To header if provided
        if (inReplyTo) {
            headers.push(`In-Reply-To: ${inReplyTo}`);
            headers.push(`References: ${inReplyTo}`);
        }

        // Combine headers and body
        const emailContent = headers.join('\r\n') + '\r\n\r\n' + body;

        // Encode to base64
        const encodedEmail = Buffer.from(emailContent)
            .toString('base64')
            .replace(/\+/g, '-')
            .replace(/\//g, '_')
            .replace(/=+$/, '');

        return {
            raw: encodedEmail
        };
    }

    async listEmails(query = 'is:unread', maxResults = 10) {
        try {
            if (!this.service) {
                throw new Error('Gmail service not initialized.');
            }

            const response = await this.service.users.messages.list({
                userId: 'me',
                q: query,
                maxResults: maxResults
            });

            const messages = response.data.messages || [];
            
            return {
                success: true,
                count: messages.length,
                messages: messages.map(msg => ({
                    id: msg.id,
                    threadId: msg.threadId
                }))
            };
        } catch (error) {
            console.error('Error listing emails:', error.message);
            return {
                success: false,
                error: error.message
            };
        }
    }

    async getEmail(messageId) {
        try {
            if (!this.service) {
                throw new Error('Gmail service not initialized.');
            }

            const response = await this.service.users.messages.get({
                userId: 'me',
                id: messageId,
                format: 'full'
            });

            const msg = response.data;
            const headers = msg.payload.headers;

            const emailData = {
                id: msg.id,
                threadId: msg.threadId,
                snippet: msg.snippet,
                internalDate: msg.internalDate
            };

            // Extract headers
            headers.forEach(header => {
                if (header.name === 'From') emailData.from = header.value;
                if (header.name === 'To') emailData.to = header.value;
                if (header.name === 'Subject') emailData.subject = header.value;
                if (header.name === 'Date') emailData.date = header.value;
            });

            // Extract body
            emailData.body = this.extractBody(msg.payload);

            return {
                success: true,
                email: emailData
            };
        } catch (error) {
            console.error('Error getting email:', error.message);
            return {
                success: false,
                error: error.message
            };
        }
    }

    extractBody(payload) {
        let body = '';

        if (payload.parts) {
            for (const part of payload.parts) {
                if (part.mimeType === 'text/plain' && part.body.data) {
                    body = Buffer.from(part.body.data, 'base64').toString('utf-8');
                    break;
                } else if (part.mimeType === 'text/html' && part.body.data) {
                    const html = Buffer.from(part.body.data, 'base64').toString('utf-8');
                    // Simple HTML strip
                    body = html.replace(/<[^>]+>/g, '');
                    break;
                }
            }
        } else if (payload.body.data) {
            body = Buffer.from(payload.body.data, 'base64').toString('utf-8');
        }

        return body || payload.snippet || '';
    }

    async markAsRead(messageId) {
        try {
            if (!this.service) {
                throw new Error('Gmail service not initialized.');
            }

            await this.service.users.messages.modify({
                userId: 'me',
                id: messageId,
                requestBody: {
                    removeLabelIds: ['UNREAD']
                }
            });

            console.log(`Email ${messageId} marked as read.`);
            
            return {
                success: true,
                messageId: messageId,
                status: 'read'
            };
        } catch (error) {
            console.error('Error marking email as read:', error.message);
            return {
                success: false,
                error: error.message
            };
        }
    }

    async getProfile() {
        try {
            if (!this.service) {
                throw new Error('Gmail service not initialized.');
            }

            const response = await this.service.users.getProfile({
                userId: 'me'
            });

            return {
                success: true,
                email: response.data.emailAddress,
                messagesTotal: response.data.messagesTotal,
                threadsTotal: response.data.threadsTotal
            };
        } catch (error) {
            console.error('Error getting profile:', error.message);
            return {
                success: false,
                error: error.message
            };
        }
    }
}

// Main MCP Server Setup
async function main() {
    const emailServer = new EmailMcpServer();

    // Authenticate
    const authSuccess = await emailServer.authenticate();
    if (!authSuccess) {
        console.error('Failed to authenticate with Gmail. Exiting.');
        process.exit(1);
    }

    // Get profile
    const profile = await emailServer.getProfile();
    if (profile.success) {
        console.log(`Connected to Gmail as: ${profile.email}`);
    }

    // Create MCP server
    const server = new McpServer({
        name: 'email-mcp',
        version: '1.0.0'
    });

    // Register tools
    server.tool(
        'send_email',
        'Send an email via Gmail',
        {
            to: {
                type: 'string',
                description: 'Recipient email address'
            },
            subject: {
                type: 'string',
                description: 'Email subject'
            },
            body: {
                type: 'string',
                description: 'Email body text'
            },
            inReplyTo: {
                type: 'string',
                description: 'Message ID to reply to (optional)'
            }
        },
        async ({ to, subject, body, inReplyTo }) => {
            console.log(`Sending email to: ${to}, subject: ${subject}`);
            const result = await emailServer.sendEmail(to, subject, body, inReplyTo);
            
            return {
                content: [
                    {
                        type: 'text',
                        text: JSON.stringify(result, null, 2)
                    }
                ]
            };
        }
    );

    server.tool(
        'draft_email',
        'Create a draft email in Gmail',
        {
            to: {
                type: 'string',
                description: 'Recipient email address'
            },
            subject: {
                type: 'string',
                description: 'Email subject'
            },
            body: {
                type: 'string',
                description: 'Email body text'
            },
            inReplyTo: {
                type: 'string',
                description: 'Message ID to reply to (optional)'
            }
        },
        async ({ to, subject, body, inReplyTo }) => {
            console.log(`Creating draft email to: ${to}, subject: ${subject}`);
            const result = await emailServer.draftEmail(to, subject, body, inReplyTo);
            
            return {
                content: [
                    {
                        type: 'text',
                        text: JSON.stringify(result, null, 2)
                    }
                ]
            };
        }
    );

    server.tool(
        'list_emails',
        'List emails from Gmail',
        {
            query: {
                type: 'string',
                description: 'Gmail search query (e.g., "is:unread", "from:example@gmail.com")',
                default: 'is:unread'
            },
            maxResults: {
                type: 'number',
                description: 'Maximum number of emails to return',
                default: 10
            }
        },
        async ({ query, maxResults }) => {
            console.log(`Listing emails with query: ${query}`);
            const result = await emailServer.listEmails(query, maxResults);
            
            return {
                content: [
                    {
                        type: 'text',
                        text: JSON.stringify(result, null, 2)
                    }
                ]
            };
        }
    );

    server.tool(
        'get_email',
        'Get details of a specific email',
        {
            messageId: {
                type: 'string',
                description: 'Gmail message ID'
            }
        },
        async ({ messageId }) => {
            console.log(`Getting email: ${messageId}`);
            const result = await emailServer.getEmail(messageId);
            
            return {
                content: [
                    {
                        type: 'text',
                        text: JSON.stringify(result, null, 2)
                    }
                ]
            };
        }
    );

    server.tool(
        'mark_email_read',
        'Mark an email as read',
        {
            messageId: {
                type: 'string',
                description: 'Gmail message ID'
            }
        },
        async ({ messageId }) => {
            console.log(`Marking email as read: ${messageId}`);
            const result = await emailServer.markAsRead(messageId);
            
            return {
                content: [
                    {
                        type: 'text',
                        text: JSON.stringify(result, null, 2)
                    }
                ]
            };
        }
    );

    server.tool(
        'get_profile',
        'Get Gmail account profile information',
        {},
        async () => {
            const result = await emailServer.getProfile();
            
            return {
                content: [
                    {
                        type: 'text',
                        text: JSON.stringify(result, null, 2)
                    }
                ]
            };
        }
    );

    // Connect server
    const transport = new StdioServerTransport();
    await server.connect(transport);

    console.log('Email MCP Server running on stdio');
}

main().catch((error) => {
    console.error('Fatal error:', error);
    process.exit(1);
});
