# Stock Article Alerter

I needed something that could scan a title from a website at anytime without maintaining a server, and AWS Lambda was perfect.

This is a serverless Python script that scrapes the latest article from a website and sends an email alert if the title contains a specific keyword.

## How It Works

1. Scrapes the target website using BeautifulSoup and extracts the latest article title and link
2. Checks if a configured keyword appears in the title
3. Sends an email notification via Gmail SMTP if a match is found
4. Sends an error notification email if scraping fails
5. It is then ran through AWS EventBridge triggers.

## Setup

### Environment Variables

| Variable         | Description                        |
| ---------------- | ---------------------------------- |
| `KEYWORD`        | The keyword to watch for in titles |
| `EMAIL_FROM`     | Gmail address to send from         |
| `EMAIL_TO`       | Email address to send alerts to    |
| `EMAIL_PASSWORD` | Gmail app password                 |

### Dependencies

- `requests`
- `beautifulsoup4`

### Deployment

0. Currently, it is not meant to be setup by others as it works by a specific URL only.
1. Set the environment variables in your AWS Lambda configuration
2. Package the script with its dependencies into a deployment zip
3. Configure a trigger (e.g. EventBridge/CloudWatch scheduled rule) to run the Lambda on your desired schedule
