variable "web_port" {
  description = "Port used to access the application"
  type        = number
  default     = 8083
}
variable "db_name" {
  type    = string
  default = "quotesdb"
}
variable "db_user" {
  type    = string
  default = "quotesuser"
}

variable "db_password" {
  type      = string
  sensitive = true
}