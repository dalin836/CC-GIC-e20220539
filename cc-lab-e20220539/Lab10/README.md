# Cloud Lab 10 Submission — Infrastructure as Code

Copy this template to `cc-lab-YOUR_ID/lab10/README.md` in your own repository. Follow [the instructions](lab10-instruction.md). Put your screenshots in `lab10/images/`, the CloudFormation templates in `lab10/cloudformation/` and your Terraform code in `lab10/terraform/`.

- **Student name:Eng Dalin**
- **Student ID:e20220539**
- **Learner Lab user name:Infrastructure as Code**
- **Where I ran Terraform** (Windows/WSL/macOS/Linux, Terraform version):Terraform v1.17.3
on linux_amd64

- **Date completed:**

---

## Part 10.1 — AWS CloudFormation

### Stack created

![Stack resources](images/01-cf-resources.png)

![Stack outputs](images/02-cf-outputs.png)

![First instance in the browser](images/03-cf-browser.png)

### Stack updated

![Resources after the update](images/04-cf-updated-resources.png)

![Outputs after the update](images/05-cf-updated-outputs.png)

![Second instance in the browser](images/06-cf-second-browser.png)

Templates: [original](cloudformation/CloudFormation_Lab_Template.yaml) · [updated](cloudformation/CloudFormation_Lab_Updated_Template.yaml)

---

## Part 10.2 — Terraform

### S3 bucket, object and policy

![terraform apply: bucket](images/07-tf-s3-apply.png)

![terraform apply: index.html](images/08-tf-object-apply.png)

![index.html in the bucket](images/09-tf-s3-ls.png)

![Bucket policy](images/10-tf-bucket-policy.png)

### Lambda function and function URL

![terraform apply: Lambda](images/11-tf-lambda-apply.png)

![function_url output](images/12-tf-function-url.png)

![Function URL in the browser](images/13-tf-function-url-browser.png)

### EC2 instance

![Security group port 3000](images/14-tf-security-group.png)

![public_ip output](images/15-tf-public-ip.png)

![React app](images/16-tf-react-app.png)

My Terraform code: [main.tf](terraform/main.tf) · [lambda.py](terraform/lambda.py) · [index.html](terraform/index.html)

---

## Questions

1. Change set
Added: [resource names with Action = Add]. The first instance was [unchanged / modified / replaced].

How to tell: the Action column shows Add, Modify or Remove. If the first instance isn't listed, it isn't being changed. If it shows Modify, check Replacement: False means it's updated in place, True means it's replaced, and Conditional means it might be.

2. Deleting one stack
CloudFormation tracks everything the stack created and deletes it in dependency order. In the console, I'd have to find each resource myself, delete them in the right order, and could easily leave one running and costing money.

3. Running terraform init again
The archive_file data source uses the hashicorp/archive provider, which wasn't installed yet. init downloads it.

4. terraform.tfstate
It records the resources Terraform manages, their IDs and attributes, and dependencies, so Terraform can compare them with the code. It can contain sensitive values in plain text and account details, so it shouldn't be committed. A stale copy from Git could also cause wrong or conflicting changes.

5. depends_on
The ACL refers to the bucket, but not to the ownership controls or public access settings. Without depends_on, Terraform might set the ACL before those are applied. New buckets disable ACLs and block public access by default, so public-read would fail.

6. CloudFormation and Terraform
Both are declarative Infrastructure as Code: I describe the resources, and the tool creates them. The difference I noticed is that CloudFormation keeps track of the stack inside AWS, while Terraform kept a local terraform.tfstate file on my computer.

## Problems and how I solved them (optional)
S3 bucket creation failed with AccessDenied. The Learner Lab blocks s3:GetBucketObjectLockConfiguration, which aws_s3_bucket calls. I removed the half-created bucket and used awscc_s3_bucket instead.
The starter files link returned "Not Found". index.html was missing, so I wrote a replacement.
Lambda creation failed with "Uploaded file must be a non-empty zip". I checked lambda.py and replaced it with my own handler that reads index.html from S3.
Terraform reported undeclared resources. I had pasted the security group inside the instance block, then lost the AMI data block while fixing it. I restored both as separate top-level blocks.
## AI note (optional)

One suggestion an AI tool gave you and how you checked it.

## Clean up

- [ ] Stack `cf-lab-stack` deleted.
- [ ] `terraform destroy` finished with *Destroy complete*.