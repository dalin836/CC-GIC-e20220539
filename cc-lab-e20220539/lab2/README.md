# Cloud Lab 2 Submission — Load Balancer and Auto Scaling

- **Student name:** [Eng Dalin]
- **Student ID:** e20220539
- **Learner Lab user name:** [Load Balancer and Auto Scaling]
- **Date completed:** [5/11/2026]

---

## Security groups

![Load balancer security group](./image/01-sg-load-balancer.png)

![Launch template security group](./image/02-sg-launch-template.png)

## Target group

![Load balancer target group](./image/03-target-group.png)

![Target group health checks](./image/04-health-checks.png)

## Application Load Balancer

![Load balancer list](./image/05-load-balancer-list.png)

![Load balancer details](./image/06-load-balancer-details.png)

## Launch template

![Auto Scaling launch template](./image/07-launch-template.png)

## Auto Scaling group

![Auto Scaling groups](./image/08-asg-list.png)

![Auto Scaling group details](./image/09-asg-details.png)

## Load balancing test

![First request](./image/10-browser-1.png)

![Second request, different host](./image/11-browser-2.png)

## Simulated application failure

![Stopping httpd](./image/12-stop-httpd.png)

![Target unhealthy or draining](./image/13-target-unhealthy.png)

![New target healthy](./image/14-target-replaced.png)

**About how many minutes passed between stopping `httpd` and the new instance becoming healthy?** [Enter the time observed]

---

## Questions

1. **Why does the page show a different host name when you refresh it?**  
   The load balancer distributes requests across multiple healthy instances. Each instance serves the page with its own host name, so a later request may be handled by a different instance.

2. **After you stopped `httpd`, the instance was still *running* in EC2, but the target group marked it *unhealthy*. What did the health check test, and why did the instance fail it?**  
   The target group's health check sent an HTTP request to the configured path and port on the instance (typically port 80). The EC2 instance was still powered on, but stopping `httpd` meant it could not serve the HTTP request, so the health check failed.

3. **Who replaced the failed instance: the load balancer, the target group, or the Auto Scaling group? Explain the role of each one.**  
   The Auto Scaling group replaced the failed instance to maintain its desired capacity. The target group checks instance health and reports unhealthy targets. The load balancer routes requests to healthy registered targets; it does not launch or replace instances.

4. **With desired 2, minimum 2 and maximum 3, how many instances run normally? In what situation could there be 3?**  
   Normally, two instances run because the desired capacity is two. There may temporarily be three while the Auto Scaling group launches a replacement for an unhealthy instance before the old one has fully terminated. The maximum setting allows that temporary extra instance.

5. **The instances' security group allows HTTP from anywhere. How could you change it so that the instances accept HTTP only from the load balancer?**  
   Remove the inbound HTTP rule that allows traffic from anywhere, then add an inbound rule for the application port (for example, TCP 80) whose source is the load balancer's security group. This allows the load balancer to reach the instances without exposing their HTTP port directly to the internet.

## Problems and how I solved them (optional)

[Add any problems you encountered and how you solved them, or remove this section.]

## AI note (optional)

[Add one suggestion an AI tool gave you and how you checked it, or remove this section.]

## Clean up

- [ ] `MyAutoScalingGroup` deleted and its instances terminated.
- [ ] `AutoScalingLaunchTemplate` deleted.
- [ ] `MyLoadBalancer` and `LoadBalancerTargetGroup` deleted.
- [ ] Both security groups deleted.
