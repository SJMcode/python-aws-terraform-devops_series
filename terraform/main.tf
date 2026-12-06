provider "aws" {}

data "aws_ami" "ubuntu" {
owners = ["aws"]
most_recent = true  
}

