# Cloud Lab 4 Submission — Amazon VPC

Student name: Dalin

Student ID: e20220539

Learner Lab user name: ENG_DALIN

Date completed: November 19, 2026

---

## VPC and internet gateway

### VPC

![VPC lab4-vpc](images/01-vpc.png)

The VPC `lab4-vpc` was created with IPv4 CIDR block `10.0.0.0/24`.

### Internet gateway attached

![Internet gateway attached to lab4-vpc](images/02-internet-gateway.png)

An internet gateway was created and attached to `lab4-vpc`, giving the VPC a route to and from the internet.

---

## Public subnet

### Public subnet

![Public subnet](images/03-public-subnet.png)

The public subnet `lab4-public-subnet` was created with IPv4 CIDR block `10.0.0.0/25`.

### Public route table

![Public route table](images/04-public-route-table.png)

The public route table contains the local route for `10.0.0.0/24` and a default route `0.0.0.0/0` pointing to the internet gateway.

### EC2 instance in the public subnet

![EC2 instance in the public subnet](images/05-ec2-public.png)

An EC2 instance was launched in `lab4-public-subnet` with auto-assign public IP enabled, so it has both a private IP and a public IP address.

### Internet test from the public subnet

![Internet test from the public subnet](images/06-test-public.png)

The internet test from the public subnet succeeded, confirming the public instance can reach the internet through the internet gateway.


---

## Private subnet

### Private subnet

![Private subnet](images/07-private-subnet.png)

The private subnet `lab4-private-subnet` was created with IPv4 CIDR block `10.0.0.128/25`.

### NAT gateway

![NAT gateway](images/08-nat-gateway.png)

A NAT gateway was created in `lab4-public-subnet` and allocated an Elastic IP address for outbound internet access.

### Private route table

![Private route table](images/09-private-route-table.png)

The private route table contains the local route for `10.0.0.0/24` and a default route `0.0.0.0/0` pointing to the NAT gateway.

### EC2 instance in the private subnet

![EC2 instance in the private subnet](images/10-ec2-private.png)

An EC2 instance `lab4-ec2-02` was launched in `lab4-private-subnet` without a public IP address.

### Internet test from the private subnet

![Internet test from the private subnet](images/11-test-private.png)

The internet test from the private subnet succeeded, confirming `lab4-ec2-02` can reach the internet through the NAT gateway.

---

## Questions

**1. The VPC is 10.0.0.0/24 and the subnets are 10.0.0.0/25 and 10.0.0.128/25. How many IP addresses does each block contain, and why do the two subnets not overlap?**

The VPC block `10.0.0.0/24` contains `2^(32 − 24) = 2^8 = 256` IP addresses. Each `/25` subnet contains `2^(32 − 25) = 2^7 = 128` IP addresses.

The two subnets do not overlap because they split the VPC CIDR at the 25th bit:

- `10.0.0.0/25` covers `10.0.0.0` through `10.0.0.127`.
- `10.0.0.128/25` covers `10.0.0.128` through `10.0.0.255`.

The address ranges are disjoint, and together they exactly cover the entire `10.0.0.0/24` VPC CIDR.

**2. Both subnets are in the same VPC. What exactly makes lab4-public-subnet public and lab4-private-subnet private?**

Being in the same VPC only means the two subnets can route traffic to each other through the VPC's local route; it does not make either one public or private. What makes `lab4-public-subnet` public is its route table: it has a default route `0.0.0.0/0` pointing to the internet gateway, and instances launched there can be assigned public IPv4 addresses (auto-assign public IP enabled), so they can send and receive traffic directly from the internet.

What makes `lab4-private-subnet` private is that its route table has no route to an internet gateway. Instead, its default route `0.0.0.0/0` points to the NAT gateway in the public subnet. Instances there are launched without public IP addresses, so they can initiate outbound internet traffic through the NAT gateway, but they cannot be reached directly from the internet.

**3. Why is the NAT gateway placed in the public subnet and not in the private one?**

A NAT gateway itself needs outbound internet access to forward traffic on behalf of private instances, so it must sit in a subnet whose route table has a route to an internet gateway — that is, a public subnet. Placing the NAT gateway in the public subnet lets it send traffic to the internet through the attached internet gateway and return the responses to the private instances.

If the NAT gateway were placed in the private subnet, the private subnet's route table would not give it a path to the internet (no internet gateway route), so it could not reach the internet at all and could not provide NAT service to anything.

**4. lab4-ec2-02 has no public IP address. Can someone on the internet open a connection to it? Can it download updates? Explain both answers.**

No, someone on the internet cannot open a connection to `lab4-ec2-02`. The instance has no public IPv4 address and no Elastic IP address, and the private subnet route table has no route to an internet gateway, so there is no public endpoint an internet host could connect to. Even if the security group allowed inbound traffic, packets from the internet would have no route to the instance.

Yes, it can download updates. Because it initiates the connection outbound, traffic flows from `lab4-ec2-02` through the private subnet's default route to the NAT gateway in `lab4-public-subnet`, then through the internet gateway to the internet. The NAT gateway tracks the connection and forwards the response (for example, update packages) back to the instance. This works for outbound-initiated traffic without a public IP, but it does not allow unsolicited inbound connections from the internet.

**5. You tested internet access with Systems Manager instead of SSH. Why did the instances need LabInstanceProfile for this?**

Systems Manager Session Manager does not require SSH, a public IP address, an open port 22, or a bastion host — all communication goes over HTTPS to Systems Manager endpoints. For that to work, the SSM agent running on each instance must be able to call AWS Systems Manager APIs (register the instance, send heartbeats and inventory, receive and execute commands). Those calls are made using the instance's IAM credentials, which are provided by the `LabInstanceProfile` instance profile attached to the instance. Without that profile, the agent would have no permissions to communicate with Systems Manager and the instance would not show up as managed, so Session Manager could not be used to test internet access.

---

## Problems and how I solved them (optional)

The main point of confusion was making sure the private subnet actually reached the internet. At first the private instance could not reach the internet because its route table still pointed only to local VPC routes and had no default route to the NAT gateway. Adding the `0.0.0.0/0` route to the NAT gateway in the private route table fixed it, and the Systems Manager internet test then succeeded.

---

## AI note (optional)

One AI suggestion was that a NAT gateway also allows instances in the private subnet to accept incoming connections from the internet. I checked this against the lab behavior and AWS documentation: that is incorrect. A NAT gateway only allows outbound-initiated connections from private instances; unsolicited inbound connections from the internet are not forwarded to private instances, which is exactly why `lab4-ec2-02` cannot be reached from the internet despite the NAT gateway existing.

---

## Clean up

- Instances terminated (`lab4-ec2-01` and `lab4-ec2-02`).
- NAT gateway deleted and its Elastic IP released.
- Internet gateway detached from `lab4-vpc` and deleted.
- `lab4-vpc` deleted.