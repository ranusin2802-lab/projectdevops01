# InfraGuard – Terraform Infrastructure as Code

## Project Overview

InfraGuard is a containerized microservices application managed using Terraform and the Docker provider.

This project demonstrates how to provision and manage Docker infrastructure using Infrastructure as Code (IaC).

## Architecture

The project contains four main services:

- **Nginx:** Reverse proxy and application gateway.
- **Web:** Flask frontend application.
- **Quotes API:** Flask backend service.
- **PostgreSQL:** Database for storing quotes.

Terraform manages the Docker network, images, containers, and persistent database volume.

## Infrastructure Resources

| Resource | Name |
|---|---|
| Docker Network | infraguard-network |
| Nginx Container | infraguard-nginx |
| Web Container | infraguard-web |
| API Container | infraguard-quotes-api |
| Database Container | infraguard-db |
| PostgreSQL Volume | infraguard-postgres-data |

## Technologies Used

- Terraform
- Docker
- Docker Compose
- Nginx
- Python Flask
- PostgreSQL
- HCL

## Terraform Files

- `main.tf` – Defines Docker infrastructure resources.
- `variables.tf` – Defines configurable variables.
- `outputs.tf` – Displays deployment information.
- `.terraform.lock.hcl` – Locks provider versions.

## Deployment Instructions

Run these commands from the `infra` directory:

```bash
terraform init
terraform fmt
terraform validate
terraform plan
terraform apply
```

Approve the deployment when Terraform asks for confirmation.

## Application Access

After successful deployment, access the application at:

**http://localhost:8083**

The Quotes API can be accessed through:

**http://localhost:8083/api/**

## Terraform Outputs

Terraform displays:

- Application URL
- Docker network name
- Nginx container name

Use:

```bash
terraform output
```

## Security

- Database credentials are provided through environment variables.
- Sensitive environment files are excluded from Git.
- Terraform state files are excluded from Git because they may contain sensitive information.

## Project Status

Successfully deployed and tested using Terraform.

The final Terraform plan reported no infrastructure changes.