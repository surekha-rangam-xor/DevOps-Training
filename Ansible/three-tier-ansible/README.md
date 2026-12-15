Three-Tier Application Deployment Using Ansible
1. Project Overview
This project demonstrates the automated deployment and configuration of a three-tier web application using Ansible on AWS EC2 instances.
The infrastructure consists of three separate servers:
Web Server: Nginx acts as a reverse proxy.
Application Server: Flask application runs using Python.
Database Server: PostgreSQL manages application data.
Ansible is used to automate server configuration, package installation, application deployment, and service management.

2. Architecture
              User / Browser
                    |
                    v
            Web Server (Nginx)
                 Port 80
                    |
                    v
         Application Server (Flask)
                Port 5000
                    |
                    v
           Database Server
             PostgreSQL
                Port 5432

3. Technologies Used
AWS EC2
Ubuntu Linux
Ansible
YAML
Nginx
Python
Flask
PostgreSQL
Ansible Vault

4. Project Structure
three-tier-ansible/
│
├── ansible.cfg
├── .gitignore
│
├── app/
│   ├── app.py
│   └── requirements.txt
│
├── inventory/
│   ├── hosts.ini.example
│   ├── group_vars/
│   │   ├── all.yml
│   │   ├── appservers.yml
│   │   ├── dbservers.yml
│   │   ├── webservers.yml
│   │   └── all/
│   │       └── db_credentials.yml.example
│   │
│   └── host_vars/
│       ├── web1.yml.example
│       ├── app1.yml.example
│       └── db1.yml.example
│
├── playbooks/
│   └── site.yml
│
└── roles/
    ├── webserver/
    ├── appserver/
    └── database/
Three-Tier Application Deployment Using Ansible
1. Project Overview
This project demonstrates the automated deployment and configuration of a three-tier web application using Ansible on AWS EC2 instances.
The infrastructure consists of three separate servers:
Web Server: Nginx acts as a reverse proxy.
Application Server: Flask application runs using Python.
Database Server: PostgreSQL manages application data.
Ansible is used to automate server configuration, package installation, application deployment, and service management.
2. Architecture
              User / Browser
                    |
                    v
            Web Server (Nginx)
                 Port 80
                    |
                    v
         Application Server (Flask)
                Port 5000
                    |
                    v
           Database Server
             PostgreSQL
                Port 5432
3. Technologies Used
AWS EC2
Ubuntu Linux
Ansible
YAML
Nginx
Python
Flask
PostgreSQL
Ansible Vault
4. Project Structure
three-tier-ansible/
│
├── ansible.cfg
├── .gitignore
│
├── app/
│   ├── app.py
│   └── requirements.txt
│
├── inventory/
│   ├── hosts.ini.example
│   ├── group_vars/
│   │   ├── all.yml
│   │   ├── appservers.yml
│   │   ├── dbservers.yml
│   │   ├── webservers.yml
│   │   └── all/
│   │       └── db_credentials.yml.example
│   │
│   └── host_vars/
│       ├── web1.yml.example
│       ├── app1.yml.example
│       └── db1.yml.example
│
├── playbooks/
│   └── site.yml
│
└── roles/
    ├── webserver/
    ├── appserver/
    └── database/
5. Prerequisites
AWS account
Three Ubuntu EC2 instances
Ansible installed on the control node
SSH access to all three servers
Python installed on managed servers
6. Configuration
Step 1: Clone the Repository
git clone YOUR_GITHUB_REPOSITORY_URL
cd three-tier-ansible
Step 2: Configure Inventory
Copy the example inventory file:
cp inventory/hosts.ini.example inventory/hosts.ini
Update the public IP addresses of your EC2 instances.
Step 3: Configure Host Variables
Copy the example files:
cp inventory/host_vars/web1.yml.example inventory/host_vars/web1.yml
cp inventory/host_vars/app1.yml.example inventory/host_vars/app1.yml
cp inventory/host_vars/db1.yml.example inventory/host_vars/db1.yml
Update the private IP addresses according to your infrastructure.
Step 4: Configure Database Credentials
Copy the example credentials file:
cp inventory/group_vars/all/db_credentials.yml.example inventory/group_vars/all/db_credentials.yml
Update the database credentials and encrypt the file:
ansible-vault encrypt inventory/group_vars/all/db_credentials.yml
Keep the Vault password private.
Step 5: Configure SSH
Update the private key path in ansible.cfg according to your SSH key location.
Ensure the control node can connect to all three EC2 instances.
7. Verify Connectivity
ansible all -m ping --ask-vault-pass
8. Deploy the Application
Execute the main playbook:
ansible-playbook playbooks/site.yml --ask-vault-pass
9. Application Testing
After successful deployment, access the application using the public IP address of the web server.
Home Page
http://WEB_SERVER_PUBLIC_IP/
Health Check
http://WEB_SERVER_PUBLIC_IP/health
Database Connection Test
http://WEB_SERVER_PUBLIC_IP/db-test
Expected results:
Home page displays the welcome message.
Health endpoint returns healthy status.
Database test confirms PostgreSQL connectivity.
10. Security Considerations
Actual server IP addresses are not included in the public repository.
Database credentials are encrypted using Ansible Vault.
Private SSH keys are excluded from Git.
.gitignore prevents sensitive configuration files from being uploaded.
Example configuration files are provided for reference.
11. Learning Outcomes
Understanding Ansible inventory and configuration.
Working with Ansible playbooks and roles.
Managing variables using group_vars and host_vars.
Encrypting sensitive information using Ansible Vault.
Automating Nginx, Flask, and PostgreSQL configuration.
Deploying a three-tier application on AWS EC2.
 
5. Prerequisites
AWS account
Three Ubuntu EC2 instances
Ansible installed on the control node
SSH access to all three servers
Python installed on managed servers

6. Configuration
Step 1: Clone the Repository
git clone YOUR_GITHUB_REPOSITORY_URL
cd three-tier-ansible
Step 2: Configure Inventory
Copy the example inventory file:
cp inventory/hosts.ini.example inventory/hosts.ini
Update the public IP addresses of your EC2 instances.
Step 3: Configure Host Variables
Copy the example files:
cp inventory/host_vars/web1.yml.example inventory/host_vars/web1.yml
cp inventory/host_vars/app1.yml.example inventory/host_vars/app1.yml
cp inventory/host_vars/db1.yml.example inventory/host_vars/db1.yml
Update the private IP addresses according to your infrastructure.
Step 4: Configure Database Credentials
Copy the example credentials file:
cp inventory/group_vars/all/db_credentials.yml.example inventory/group_vars/all/db_credentials.yml
Update the database credentials and encrypt the file:
ansible-vault encrypt inventory/group_vars/all/db_credentials.yml
Keep the Vault password private.
Step 5: Configure SSH
Update the private key path in ansible.cfg according to your SSH key location.
Ensure the control node can connect to all three EC2 instances.

7. Verify Connectivity
ansible all -m ping --ask-vault-pass

8. Deploy the Application
Execute the main playbook:
ansible-playbook playbooks/site.yml --ask-vault-pass

9. Application Testing
After successful deployment, access the application using the public IP address of the web server.
Home Page
http://WEB_SERVER_PUBLIC_IP/
Health Check
http://WEB_SERVER_PUBLIC_IP/health
Database Connection Test
http://WEB_SERVER_PUBLIC_IP/db-test
Expected results:
Home page displays the welcome message.
Health endpoint returns healthy status.
Database test confirms PostgreSQL connectivity.

10. Security Considerations
Actual server IP addresses are not included in the public repository.
Database credentials are encrypted using Ansible Vault.
Private SSH keys are excluded from Git.
.gitignore prevents sensitive configuration files from being uploaded.
Example configuration files are provided for reference.

11. Learning Outcomes
Understanding Ansible inventory and configuration.
Working with Ansible playbooks and roles.
Managing variables using group_vars and host_vars.
Encrypting sensitive information using Ansible Vault.
Automating Nginx, Flask, and PostgreSQL configuration.
Deploying a three-tier application on AWS EC2.
 
 
