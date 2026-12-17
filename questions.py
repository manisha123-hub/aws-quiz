
import sqlite3

conn = sqlite3.connect("database.db")

questions = [
    (
        "Which AWS service provides virtual servers in the cloud?",
        "Amazon S3",
        "Amazon EC2",
        "Amazon RDS",
        "AWS Lambda",
        "B",
        "Amazon EC2 provides resizable virtual servers in the cloud."
    ),
    (
        "Which AWS service is used for object storage?",
        "Amazon EC2",
        "Amazon RDS",
        "Amazon S3",
        "Amazon VPC",
        "C",
        "Amazon S3 is an object storage service."
    ),
    (
        "Which AWS service is used to manage relational databases?",
        "Amazon RDS",
        "Amazon CloudFront",
        "Amazon Route 53",
        "AWS IAM",
        "A",
        "Amazon RDS makes it easier to set up and manage relational databases."
    ),
    (
        "Which AWS service manages users, groups, and permissions?",
        "Amazon S3",
        "AWS IAM",
        "Amazon EC2",
        "Amazon CloudWatch",
        "B",
        "AWS IAM manages access to AWS resources."
    ),
    (
        "Which AWS service is used for monitoring AWS resources?",
        "Amazon CloudWatch",
        "Amazon S3",
        "AWS IAM",
        "Amazon VPC",
        "A",
        "Amazon CloudWatch monitors AWS resources and applications."
    ),
    (
        "Which AWS service provides content delivery with low latency?",
        "Amazon RDS",
        "Amazon EC2",
        "Amazon CloudFront",
        "AWS IAM",
        "C",
        "Amazon CloudFront is a content delivery network (CDN)."
    )
]

cursor = conn.cursor()

cursor.executemany("""
    INSERT INTO questions (
        question, option_a, option_b, option_c, option_d,
        correct_answer, explanation
    )
    VALUES (?, ?, ?, ?, ?, ?, ?)
""", questions)

conn.commit()
conn.close()

print("Sample AWS questions added successfully!")

