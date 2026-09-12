# Stock Article Alerter

I needed something that could check a website's latest headline at any time, without running a server. AWS Lambda was a perfect fit.

This is a serverless Python script. It scrapes the newest article from a website and emails you an alert if the title contains a chosen keyword.

## How It Works

1. Scrapes the target website with BeautifulSoup and pulls out the latest article's title and link
2. Checks whether the configured keyword appears in the title
3. Sends an email through Gmail SMTP if it matches
4. Sends an error email if the scrape fails
5. AWS EventBridge triggers the whole thing on a schedule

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

0. Right now this is not meant for others to set up. It only works with one specific URL.
1. Set the environment variables in your AWS Lambda configuration
2. Package the script and its dependencies into a deployment zip
3. Add a trigger (for example an EventBridge/CloudWatch scheduled rule) to run the Lambda on the schedule you want

## Experience Gained

- Shipped a serverless scraper on AWS Lambda with 0 servers to maintain: 1 Python file, 2 dependencies (`requests`, `beautifulsoup4`), triggered on a schedule by EventBridge.
- Sent alerts over Gmail SMTP with SSL on port 465 through 2 email paths — a keyword-match alert and an error alert when the scrape fails — so a broken page is never silent.
- Kept all 6 settings (the keyword, 2 URL parts and 3 email values) in Lambda environment variables, with no secrets in the code.
