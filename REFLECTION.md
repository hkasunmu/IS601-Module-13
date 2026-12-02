# Module 13 Reflection

For Module 13, I learned how to implement JWT authentication and create registration and login pages using FastAPI, HTML, CSS, and JavaScript. This assignment helped me understand how the front end and back end communicate with each other.

One of the things I learned was how JWT tokens are created when a user successfully logs in. I also learned how passwords are securely hashed before being stored in the database. Client-side validation helped prevent users from entering incorrect information, such as invalid emails or short passwords.

Another important part of this assignment was using Playwright to test the application. I created positive and negative tests to make sure the application could handle both correct and incorrect information.

I experienced several challenges while completing this assignment. Initially, my GitHub Actions workflow failed because of missing password-hashing functions and an issue with importing the JWT router. I also experienced a Docker security scan failure because of vulnerabilities in the operating system packages. I was able to resolve this by updating my Dockerfile.

After making these corrections, all four Playwright tests passed, and my GitHub Actions workflow successfully completed. The Docker image was also deployed to Docker Hub.

Although this assignment was challenging, it helped me better understand authentication, automated testing, security, and CI/CD. I also learned the importance of reviewing error messages and troubleshooting problems instead of giving up. Overall, this assignment helped me become more comfortable with connecting different parts of an application and testing them together.
