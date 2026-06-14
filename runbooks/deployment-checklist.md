# Website Deployment Checklist

1. Confirm the release branch/commit and expected change summary.
2. Back up current environment variables and deployment notes.
3. Run build checks and confirm no missing runtime variables.
4. Deploy to staging or preview first when available.
5. Validate homepage, key pages, forms, assets, mobile layout, and SSL.
6. Check Nginx/application logs for errors.
7. Run `python scripts/uptime_check.py https://d3fsolutions.com.ng`.
8. Record deployment time, commit, validator, and outcome.
