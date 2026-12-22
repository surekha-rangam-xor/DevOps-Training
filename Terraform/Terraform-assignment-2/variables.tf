variable "aws_region" {
  description = "AWS region"
  type        = string
  default     = "us-west-1"
}

variable "vpc_cidr" {
  description = "CIDR block for custom VPC"
  type        = string
  default     = "10.0.0.0/16"
}

variable "public_subnets" {
  description = "Public subnet CIDR blocks"
  type        = map(string)

  default = {
    public_1 = "10.0.1.0/24"
    public_2 = "10.0.2.0/24"
  }
}

variable "private_subnets" {
  description = "Private subnet CIDR blocks"
  type        = map(string)

  default = {
    private_1 = "10.0.3.0/24"
    private_2 = "10.0.4.0/24"
  }
}

variable "availability_zones" {
  description = "Availability zones for subnets"
  type        = list(string)

  default = [
    "us-west-1a",
    "us-west-1c"
  ]
}

variable "ami_id" {
  description = "Amazon Linux 2023 AMI ID"
  type        = string
  default     = "ami-0b27a4aec66219d7c"
}

variable "instance_type" {
  description = "EC2 instance type"
  type        = string
  default     = "t3.micro"
}

variable "key_name" {
  description = "Existing AWS EC2 key pair name"
  type        = string
  default     = "terraform-ec2-key"
}

variable "project_name" {
  description = "Name of the Terraform project"
  type        = string
  default     = "surekha-Task-2"
}

variable "ssh_allowed_cidr" {
  description = "Approved public IP range for SSH access"
  type        = list(string)
}
