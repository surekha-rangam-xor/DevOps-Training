
terraform {
  required_providers {
    aws = {
      source  = "hashicorp/aws"
      version = "~> 6.0"
    }
  }
}

provider "aws" {
  region = "ap-south-1"
}

variable "my_ip" {
  description = "Public IP address for SSH access"
  type        = string
}



# Get the VPC
data "aws_vpc" "task1" {
  id = "vpc-00320d0089e560ffe"
}

# Get the public subnet
data "aws_subnet" "task1_public" {
  id = "subnet-09159935edcc539e6"
}

# Create Security Group
resource "aws_security_group" "ec2_sg" {
  name        = "task-1-terraform-sg"
  description = "Allow SSH access"
  vpc_id      = data.aws_vpc.task1.id

  ingress {
    description = "SSH access"
    from_port   = 22
    to_port     = 22
    protocol    = "tcp"
    cidr_blocks = ["${var.my_ip}/32"]
  }

  egress {
    from_port   = 0
    to_port     = 0
    protocol    = "-1"
    cidr_blocks = ["0.0.0.0/0"]
  }
}

# Create EC2 Instance
resource "aws_instance" "my_server" {
  ami           = "ami-0d2016adb864ead31"
  instance_type = "t3.micro"

  subnet_id                   = data.aws_subnet.task1_public.id
  vpc_security_group_ids      = [aws_security_group.ec2_sg.id]
  associate_public_ip_address = true

  key_name = "terraform-ec2-key"

  tags = {
    Name = "Surekha-Task-1"
  }
}

# Output Public IP
output "instance_public_ip" {
  value = aws_instance.my_server.public_ip
}

# Output Public DNS
output "instance_public_dns" {
  value = aws_instance.my_server.public_dns
}
 