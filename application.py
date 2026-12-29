import os
import boto3
from flask import Flask, request, redirect

application = Flask(__name__)

BUCKET_NAME = os.environ.get("MY_BUCKET_NAME")
SNS_TOPIC_ARN = os.environ.get("MY_SNS_TOPIC_ARN")
AWS_REGION = os.environ.get("AWS_REGION", "ap-south-2")

s3_client = boto3.client("s3", region_name=AWS_REGION)
sns_client = boto3.client("sns", region_name=AWS_REGION)

# 1. Show upload form AND list existing files in S3 with a Delete button
@application.route("/", methods=["GET"])
def home_page():
    response = s3_client.list_objects_v2(Bucket=BUCKET_NAME)
    files_html = ""
    if "Contents" in response:
        for obj in response["Contents"]:
            key = obj["Key"]
            files_html += f"""
            <li>
                {key} ({obj['Size']} bytes)
                <form action="/delete" method="post" style="display:inline; margin-left:10px;">
                    <input type="hidden" name="filename" value="{key}">
                    <button type="submit">Delete</button>
                </form>
            </li>
            """
    else:
        files_html = "<li>No files uploaded yet.</li>"

    return f"""
    <h2>Upload a File to AWS S3</h2>
    <form action="/upload" method="post" enctype="multipart/form-data">
        <input type="file" name="user_file" required>
        <button type="submit">Upload to Cloud</button>
    </form>
    <hr>
    <h3>Files Currently in S3 Bucket ({BUCKET_NAME}):</h3>
    <ul>{files_html}</ul>
    """

# 2. Handle the file upload and send SNS email
@application.route("/upload", methods=["POST"])
def upload_file():
    uploaded_file = request.files["user_file"]
    s3_client.upload_fileobj(uploaded_file, BUCKET_NAME, uploaded_file.filename)

    if SNS_TOPIC_ARN:
        sns_client.publish(
            TopicArn=SNS_TOPIC_ARN,
            Subject="New File Uploaded to S3",
            Message=f"File '{uploaded_file.filename}' was uploaded to '{BUCKET_NAME}'.",
        )

    return redirect("/")

# 3. NEW: Delete a file from S3 using the AWS SDK
@application.route("/delete", methods=["POST"])
def delete_file():
    filename = request.form.get("filename")
    if filename:
        s3_client.delete_object(Bucket=BUCKET_NAME, Key=filename)
    return redirect("/")

if __name__ == "__main__":
    application.run(debug=True)
