# ============================================
# Cloud Resume Challenge - Variables
# ============================================

variable "aws_region" {
  description = "AWS region for resources"
  type        = string
  default     = "us-east-1"
}

variable "environment" {
  description = "Environment name"
  type        = string
  default     = "production"
}

variable "domain_name" {
  description = "Domain name for the resume website"
  type        = string
  default     = "madupadilshancv.me"
}

variable "project_name" {
  description = "Project name for resource naming"
  type        = string
  default     = "cloud-resume"
}

variable "s3_bucket_name" {
  description = "S3 bucket name for website hosting"
  type        = string
  default     = "madupadilshancv-resume"
}
