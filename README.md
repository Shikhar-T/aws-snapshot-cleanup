# AWS Snapshot Cleanup Automation

## Project Overview

This project is an AWS serverless cost optimization solution built using Python, Boto3, AWS Lambda, and Amazon EventBridge.

The automation identifies and deletes stale EBS snapshots to reduce unnecessary AWS storage costs.

A snapshot is considered stale if:

- The associated EBS volume no longer exists
- The EBS volume exists but is not attached to any EC2 instance

The Lambda function runs automatically every day using an EventBridge cron schedule.

---

## Architecture

EventBridge (Cron Schedule)
        ↓
AWS Lambda
        ↓
Python Boto3 Script
        ↓
Identify and Delete Stale Snapshots

---

## AWS Services Used

- AWS Lambda
- Amazon EC2
- Amazon EBS
- Amazon EventBridge
- AWS IAM
- Amazon CloudWatch Logs
- Python Boto3

---

## Workflow

1. EventBridge triggers the Lambda function daily
2. Lambda fetches all EBS snapshots
3. Checks whether the volume exists
4. Verifies whether the volume is attached to an EC2 instance
5. Deletes stale snapshots automatically

---

## IAM Permissions

- ec2:DescribeSnapshots
- ec2:DeleteSnapshot
- ec2:DescribeVolumes
- ec2:DescribeInstances

---

## EventBridge Cron Schedule

```bash
cron(0 1 * * ? *)
```

Runs daily at 1:00 AM UTC.

---

## Project Structure

```bash
aws-snapshot-cleanup/
│
├── lambda_function.py
├── policy.json
├── README.md
└── .gitignore
```
---

## Deployment Steps

1. Create an EC2 instance and EBS snapshot
2. Create AWS Lambda function
3. Paste Python Boto3 script
4. Attach IAM policy to Lambda role
5. Configure EventBridge cron schedule
6. Test Lambda and verify CloudWatch logs

---

## Use Case

This project automates stale EBS snapshot cleanup to optimize AWS cloud storage costs using serverless automation.

---

## Future Improvements

- Delete snapshots older than specific days
- Add SNS email notifications
- Multi-region cleanup
- Tag-based filtering
- Dry-run mode

---

## Author

Shikhar Tiwari

