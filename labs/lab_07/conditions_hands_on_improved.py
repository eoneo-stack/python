# ========================================================================================
# PROJECT DEPLOYMENT ELIGIBILITY CHECKER
# IMPROVED VERSION OF THE ORIGINAL HANDS-ON CHALLENGE
# ========================================================================================

# Store the project name.
PROJECT_NAME = "Deploy.dev"

# Store the project testing status.
TEST_DONE = True

# Store the security verification status.
SECURITY_VERIFIED = True

# Store the selected deployment environment.
DEPLOYMENT_ENVIRONMENT = "production"

# Store whether production deployment has received additional approval.
PRODUCTION_APPROVED = False


# First check whether the project has passed testing.
if TEST_DONE:

    # Confirm that project testing has been completed.
    print(f"{PROJECT_NAME} has passed project testing.")

    # Secondly check whether the project has passed security verification.
    if SECURITY_VERIFIED:

        # Confirm that security verification has passed.
        print(f"{PROJECT_NAME} has passed security verification.")

        # Check whether the selected deployment environment is development.
        if DEPLOYMENT_ENVIRONMENT == "development":

            # Proceed with development deployment.
            print(f"Deploying {PROJECT_NAME} to the development environment.")

        # Check whether the selected deployment environment is staging.
        elif DEPLOYMENT_ENVIRONMENT == "staging":

            # Proceed with staging deployment.
            print(f"Deploying {PROJECT_NAME} to the staging environment.")

        # Check whether the selected deployment environment is production.
        elif DEPLOYMENT_ENVIRONMENT == "production":

            # Check whether additional production approval has been received.
            if PRODUCTION_APPROVED:

                # Proceed with production deployment.
                print(
                    f"Deploying {PROJECT_NAME} to the production environment.")

            # Handle production deployment without additional approval.
            else:

                # Explain why production deployment cannot proceed.
                print("Production deployment requires additional approval.")

        # Handle an unrecognized deployment environment.
        else:

            # Explain that the selected environment is invalid.
            print(f"Invalid deployment environment: {DEPLOYMENT_ENVIRONMENT}")

    # Handle failed security verification.
    else:

        # Explain why deployment cannot proceed.
        print(f"{PROJECT_NAME} has failed security verification. Deployment blocked.")

# Handle incomplete project testing.
else:

    # Explain why deployment cannot proceed.
    print("Complete all project testing requirements before deployment.")


# ========================================================================================
# AUTHOR: ESERU JOHN PAUL
# ========================================================================================
