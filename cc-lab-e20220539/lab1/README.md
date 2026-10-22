# Cloud Lab 1 Submission — Amazon EC2

Student name: Dalin

Student ID: e20220539

Learner Lab user name: ENG_DALIN

Date completed: October 22, 2026

---

## Part 1.1 — An Amazon EC2 Walkthrough

### Security group

![Security group](images/01-security-group.png)

The security group is named `aws-bootstrap-security-group` with security group ID `sg-0d5a6e8983df532be`. It was created in the `aws-bootstrap` VPC and owned by account `240553982526`.

### Security group inbound rules

![Security group inbound rules](images/01-security-group.png)

The inbound rules include:

- **SSH (port 22)** — Source: `0.0.0.0/0` — Allows SSH connections from any IP address.
- **HTTP (port 80)** — Source: `0.0.0.0/0` — Allows HTTP web traffic from any IP address.

### Key pair

![Key pair](images/02-key-pair.png)

The key pair is named `aws-bootstrap-key-pair` with key pair type `rsa`, created on `2026/10/22 13:46 GMT+7`. The key fingerprint is `key-006270874382f83dd`.

### Instance details

![Instance details](images/03-instance-details.png)

The instance was launched using the Amazon Linux 2 AMI provided by Educative. The instance details show:

- **Instance state:** Running
- **Instance IP:** `54.87.141.126`
- **Private IP:** `172.31.39.63` (hostname: `ip-172-31-39-63.ec2.internal`)
- **Instance type:** t2.micro (as shown in screenshot)

### Browser test

![Browser test](images/04-browser-test.png)

Navigating to `http://54.87.141.126` in the browser displays:

> Hello World from Educative
> (ip-172-31-39-63.ec2.internal)

### SSH connection

![SSH connection](images/05-ssh-connection.png)

The SSH connection was established using the following command:

```bash
ssh -i ~/.ssh/aws-bootstrap-key-pair.pem ec2-user@54.87.141.126
```

The host key fingerprint is `SHA256:dNZLsjWEpt+VtqtzcsEvpyJcx4kzuWpk9yGo77+ygbI`.

**Did you connect with your own SSH client or with EC2 Instance Connect?**

I connected with my own SSH client (using the downloaded `.pem` key file) rather than using EC2 Instance Connect.

---

## Part 1.2 — EC2 Web Solution (Challenge)

### Launch configuration

![Launch configuration](images/06-challenge-launch..png)

The challenge instance was launched with the following configuration:

- **Name:** `ec2-challenge-instance`
- **AMI:** Amazon Linux 2023 AMI 2023.12 (`ami-08c46876c64a927b8`)
- **Instance type:** `t3.micro`
- **Number of instances:** 1

### Security group

![Challenge security group](images/07-challenge-security-group.png)

The challenge security group is named `ec2-challenge-security-group` with security group ID `sg-0a91e7ba775956e4d`. It has 2 inbound permission entries (SSH on port 22 and HTTP on port 80).

### Running instance

![Challenge instance](images/08-challenge-instance.png)

The challenge instance is running with:

- **Instance:** `ec2-challenge-instance`
- **Public IP:** `34.229.44.253`
- **Private IP:** `172.31.38.214` (hostname: `ip-172-31-38-214.ec2.internal`)

### Commands on the instance

![Terminal commands](images/09-challenge-terminal.png)

First, I connected via SSH:

```bash
ssh -o IdentitiesOnly=yes -i /home/dalin/.ssh/ec2-challenge-key-pair.pem ec2-user@34.2...
```

Then I installed the web server and created the index.html file:

```bash
sudo dnf install -y httpd
echo "Welcome to the EC2 Challenge" | sudo tee /var/www/html/index.html
```

Note: The `sudo dnf install -y httpd` command reported that `httpd-2.4.69-1.amzn2023.0.2.x86_64` was already installed, indicating the package was pre-configured. The `echo` command successfully wrote "Welcome to the EC2 Challenge" to `/var/www/html/index.html`.

### Browser test

![Welcome to the EC2 Challenge](images/10-challenge-browser.png)

Navigating to `http://34.229.44.253` in the browser displays:

> Welcome to the EC2 Challenge

---

## Questions

**1. Your security group has an SSH rule and an HTTP rule. What does each one let you do? What would stop working if you deleted the HTTP rule?**

- The **SSH rule** (port 22) allows secure remote shell connections to the EC2 instance from your local machine, so you can log in and run commands.
- The **HTTP rule** (port 80) allows inbound HTTP web traffic, so visitors can access the web server hosted on the instance via a browser.
- If you deleted the **HTTP rule**, the web page would stop loading in the browser. You would no longer be able to access `http://<instance-ip>` — the browser request would time out or be rejected. SSH access would still work since that uses port 22, which is unaffected.

**2. In Part 1.1 you never logged in to install the web server. What installed it, and when did it run?**

The web server (Apache/httpd) was installed automatically by the **EC2 User Data script**. User Data is a startup script that AWS runs automatically during the instance launch process, before the instance is ready for SSH connections. It ran at boot time as part of the initial instance provisioning — that is when the "Hello World from Educative" page was created and the web server was started.

**3. Why does the web page open with `http://` but not with `https://`?**

The security group only has an **HTTP rule (port 80)** open — there is no **HTTPS rule (port 443)**. Additionally, no SSL/TLS certificate has been configured on the web server. HTTPS requires both: (a) the security group to allow inbound traffic on port 443, and (b) an SSL/TLS certificate installed and configured on the web server (e.g., Apache virtual host configured for SSL). Since neither is set up, `https://` fails while `http://` works.

**4. Part 1.2 asked for a 10 GiB root volume. Where in the launch settings did you set it, and how can you check the size on the running instance?**

- **Where set:** The 10 GiB root volume size was configured in the **Storage** section of the launch wizard (Step 4: "Add Storage" / "Configure storage"). The default root volume (`/dev/xvda` or `/dev/sda1`) was set to 10 GiB with the "Delete on termination" flag enabled.
- **How to check on running instance:** You can verify the volume size by running `df -h /` in the terminal on the instance. This shows the total and available disk space. Alternatively, `lsblk` lists block devices and their sizes. In the AWS EC2 console, you can also check under **EC2 > Volumes** for the attached EBS volume and its size.

---

## Problems and how I solved them

No significant problems were encountered during this lab. All instances launched and connected successfully on the first attempt.

---

## AI note

No AI tool suggestions were used for this lab.

---

## Clean up

**Part 1.1:** instance terminated, key pair (`aws-bootstrap-key-pair`) and security group (`aws-bootstrap-security-group`) deleted.

**Part 1.2:** instance terminated, security group (`ec2-challenge-security-group`) deleted.