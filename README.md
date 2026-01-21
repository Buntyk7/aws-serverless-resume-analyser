# AWS Serverless Resume Analyzer

## Description
This project is a serverless AWS cloud application.
When a resume (PDF) is uploaded to Amazon S3, an AWS Lambda function is triggered automatically to extract resume text.

## Technologies Used
- AWS S3
- AWS Lambda
- AWS CloudWatch
- Python
- PyPDF2

## Architecture Flow
1. Upload resume to S3
2. S3 triggers Lambda
3. Lambda extracts PDF text
4. Logs stored in CloudWatch

## Learning Outcomes
- Serverless architecture
- Event-driven cloud automation
- AWS monitoring and logging
