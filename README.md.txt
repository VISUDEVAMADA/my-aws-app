# AWS S3 Uploader & SNS Notifier (Flask + Elastic Beanstalk)

## Required AWS Resources
1. **S3 Bucket:** Standard private bucket for storing uploaded files.
2. **SNS Topic:** Standard topic with an Email subscription.
3. **IAM Role (`MyBeanstalkAppRole`):** EC2 role with `AmazonS3FullAccess` and `AmazonSNSFullAccess`.

## Elastic Beanstalk Environment Properties
* `MY_BUCKET_NAME`: my-first-learning-bucket-2026-test1
* `MY_SNS_TOPIC_ARN`: arn:aws:sns:ap-south-2:566856298341:FileUploadAlerts
* `AWS_REGION`: `ap-south-2`
