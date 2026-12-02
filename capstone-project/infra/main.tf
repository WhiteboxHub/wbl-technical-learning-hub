# ==============================================================================
# Wednesday: The Rented Workshop
# AWS Infrastructure as Code (Terraform)
# Provisions VPC, Subnets, IAM Least-Privilege Role, S3 Archive, and Compute.
# ==============================================================================

terraform {
  required_version = ">= 1.5.0"
  required_providers {
    aws = {
      source  = "hashicorp/aws"
      version = "~> 5.0"
    }
  }
}

provider "aws" {
  region = var.aws_region

  default_tags {
    tags = {
      Project     = "Bistro-Capstone"
      Environment = var.environment
      Week        = "Week-1"
      StoryAnchor = "The-Rented-Workshop"
      ManagedBy   = "Terraform"
    }
  }
}

# --- VPC & Networking ---
resource "aws_vpc" "bistro_vpc" {
  cidr_block           = "10.0.0.0/16"
  enable_dns_hostnames = true
  enable_dns_support   = true

  tags = {
    Name = "bistro-capstone-vpc"
  }
}

resource "aws_internet_gateway" "bistro_igw" {
  vpc_id = aws_vpc.bistro_vpc.id

  tags = {
    Name = "bistro-capstone-igw"
  }
}

resource "aws_subnet" "public_subnet_a" {
  vpc_id                  = aws_vpc.bistro_vpc.id
  cidr_block              = "10.0.1.0/24"
  availability_zone       = "${var.aws_region}a"
  map_public_ip_on_launch = true

  tags = {
    Name = "bistro-public-subnet-a"
  }
}

resource "aws_route_table" "public_rt" {
  vpc_id = aws_vpc.bistro_vpc.id

  route {
    cidr_block = "0.0.0.0/0"
    gateway_id = aws_internet_gateway.bistro_igw.id
  }

  tags = {
    Name = "bistro-public-rt"
  }
}

resource "aws_route_table_association" "public_assoc_a" {
  subnet_id      = aws_subnet.public_subnet_a.id
  route_table_id = aws_route_table.public_rt.id
}

# --- Security Group (Least Privilege) ---
resource "aws_security_group" "bistro_sg" {
  name        = "bistro-app-security-group"
  description = "Allow inbound HTTP to Bistro API and outbound traffic"
  vpc_id      = aws_vpc.bistro_vpc.id

  ingress {
    description = "HTTP traffic to API"
    from_port   = 80
    to_port     = 80
    protocol    = "tcp"
    cidr_blocks = ["0.0.0.0/0"]
  }

  ingress {
    description = "Direct container port"
    from_port   = 8000
    to_port     = 8000
    protocol    = "tcp"
    cidr_blocks = ["0.0.0.0/0"]
  }

  egress {
    description = "Allow all outbound traffic"
    from_port   = 0
    to_port     = 0
    protocol    = "-1"
    cidr_blocks = ["0.0.0.0/0"]
  }

  tags = {
    Name = "bistro-sg"
  }
}

# --- S3 Bucket for Receipts & Rollups ---
resource "aws_s3_bucket" "receipts_bucket" {
  bucket_prefix = "bistro-capstone-receipts-"
  force_destroy = true # Enables clean automated teardown during exit check

  tags = {
    Name = "bistro-receipts-bucket"
  }
}

resource "aws_s3_bucket_public_access_block" "block_public" {
  bucket = aws_s3_bucket.receipts_bucket.id

  block_public_acls       = true
  block_public_policy     = true
  ignore_public_acls      = true
  restrict_public_buckets = true
}

resource "aws_s3_bucket_server_side_encryption_configuration" "bucket_crypto" {
  bucket = aws_s3_bucket.receipts_bucket.id

  rule {
    apply_server_side_encryption_by_default {
      sse_algorithm = "AES256"
    }
  }
}

# --- IAM Role & Least Privilege Policy ---
resource "aws_iam_role" "app_role" {
  name = "bistro-app-execution-role"

  assume_role_policy = jsonencode({
    Version = "2012-10-17"
    Statement = [
      {
        Action = "sts:AssumeRole"
        Effect = "Allow"
        Principal = {
          Service = "ec2.amazonaws.com"
        }
      }
    ]
  })
}

resource "aws_iam_policy" "s3_access_policy" {
  name        = "bistro-s3-least-privilege-policy"
  description = "Strict least-privilege policy for Bistro order receipt archiving"

  policy = jsonencode({
    Version = "2012-10-17"
    Statement = [
      {
        Effect = "Allow"
        Action = [
          "s3:PutObject",
          "s3:GetObject"
        ]
        Resource = "${aws_s3_bucket.receipts_bucket.arn}/*"
      },
      {
        Effect = "Allow"
        Action = [
          "s3:ListBucket"
        ]
        Resource = aws_s3_bucket.receipts_bucket.arn
      }
    ]
  })
}

resource "aws_iam_role_policy_attachment" "attach_s3" {
  role       = aws_iam_role.app_role.name
  policy_arn = aws_iam_policy.s3_access_policy.arn
}

resource "aws_iam_instance_profile" "app_profile" {
  name = "bistro-app-instance-profile"
  role = aws_iam_role.app_role.name
}

# --- EC2 Demonstration Host ---
resource "aws_instance" "demo_host" {
  ami                  = var.ami_id
  instance_type        = var.instance_type
  subnet_id            = aws_subnet.public_subnet_a.id
  vpc_security_group_ids = [aws_security_group.bistro_sg.id]
  iam_instance_profile = aws_iam_instance_profile.app_profile.name

  user_data = <<-EOF
              #!/bin/bash
              yum update -y
              yum install -y docker
              systemctl start docker
              systemctl enable docker
              usermod -a -G docker ec2-user
              EOF

  tags = {
    Name = "bistro-capstone-demo-node"
  }
}
