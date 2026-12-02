output "vpc_id" {
  description = "VPC ID of the Rented Workshop"
  value       = aws_vpc.bistro_vpc.id
}

output "instance_public_ip" {
  description = "Public IP address of the Capstone demo host"
  value       = aws_instance.demo_host.public_ip
}

output "s3_bucket_name" {
  description = "S3 bucket for order receipts and rollups"
  value       = aws_s3_bucket.receipts_bucket.id
}

output "iam_role_arn" {
  description = "Least privilege IAM execution role ARN"
  value       = aws_iam_role.app_role.arn
}

output "verification_command" {
  description = "Health verification command for live demo"
  value       = "curl -s http://${aws_instance.demo_host.public_ip}:8000/healthz"
}
