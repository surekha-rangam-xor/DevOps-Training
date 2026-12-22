
variable "project_name" {
  description = "Project name"
  type        = string
}

variable "vpc_id" {
  description = "VPC ID where security group will be created"
  type        = string
}

variable "ssh_allowed_cidr" {
  description = "Approved public IP range for SSH access"
  type        = list(string)
}
 