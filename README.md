# DevOps Interview - Troubleshooting Exercise

## Overview
**Time Limit:** 20-35 minutes  

## Scenario
You've been asked to troubleshoot a production application that was recently deployed but is experiencing multiple issues. The application should be a simple web service that serves a health check endpoint.

## Your Task

### Part 1: Troubleshooting (20-25 minutes)
1. Identify all issues preventing the application from running
2. Fix each issue systematically
3. Ensure the application starts successfully and responds to requests

### Part 2: Kubernetes Deployment (Bonus - 5-10 minutes)
4. **BONUS TASK:** Create Kubernetes manifests to deploy the application:
   - Deployment manifest
   - Service manifest
   - Include proper resource limits, health checks, and environment variables
   - Place manifests in a `k8s/` directory
   - Manifests should pass validation (GitHub Actions workflow will check)
   - You can manually trigger the validation workflow from the Actions tab

## Setup Instructions (For Candidate)
1. Review the provided files in this directory:
   - `Dockerfile` - Container configuration
   - `app.py` - Python Flask application
   - `requirements.txt` - Python dependencies
   - `start.sh` - Startup script
2. Attempt to build and run the application using Docker
3. Troubleshoot any issues you encounter
4. Fix all problems and verify the application works
5. Test that the application responds to HTTP requests

## Success Criteria

### Part 1: Troubleshooting
- Application builds successfully
- Application starts without errors
- Application responds to HTTP requests on the expected port
- All dependencies are properly installed
- No permission errors in logs
- Follows Docker security best practices
- Production-ready configuration

### Part 2: Kubernetes (Bonus)
- Deployment manifest created with proper configuration
- Service manifest exposes the application correctly
- Resource limits and requests defined
- Health checks (liveness/readiness probes) configured
- Environment variables properly set
- Non-root user security context configured
- Proper labels and selectors used

## Hints

### For Troubleshooting:
- Check Dockerfile for issues
- Verify all dependencies are included
- Check port configurations
- Review file permissions
- Consider architecture compatibility
- Look for security best practices
- Check for production-ready setup
- Review all configuration files

### For Kubernetes:
- Use appropriate API versions
- Set resource limits and requests
- Configure health check endpoints
- Use proper service types (ClusterIP recommended)
- Include security context for non-root user
- Set environment variables from the fixed application