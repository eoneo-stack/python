# ========================================================================================
# PROJECT DEPLOYMENT ELIGIBILITY CHECKER
# EXPECTED SOLUTION
# ========================================================================================

# CODE PURPOSE: Evaluate project deployment eligibility using environment-specific rules
# and conditional statements.

# Store the project name.
PROJECT_NAME = "Deploy.dev"

# Store the selected deployment environment.
DEPLOYMENT_ENVIRONMENT = "production"

# Store whether project testing has passed.
TESTS_PASSED = True

# Store whether security verification has passed.
SECURITY_VERIFIED = True

# Store whether production deployment has received approval.
PRODUCTION_APPROVED = False


# Check whether the selected deployment environment is recognized.
if DEPLOYMENT_ENVIRONMENT == "development" or DEPLOYMENT_ENVIRONMENT == "staging" or DEPLOYMENT_ENVIRONMENT == "production":

    # Check whether the project has passed testing and security verification.
    if TESTS_PASSED and SECURITY_VERIFIED:

        # Handle development deployment.
        if DEPLOYMENT_ENVIRONMENT == "development":

            # Confirm that development deployment is permitted.
            print(f"{PROJECT_NAME} is eligible for development deployment.")

        # Handle staging deployment.
        elif DEPLOYMENT_ENVIRONMENT == "staging":

            # Confirm that staging deployment is permitted.
            print(f"{PROJECT_NAME} is eligible for staging deployment.")

        # Handle production deployment.
        elif DEPLOYMENT_ENVIRONMENT == "production":

            # Check whether production deployment has received additional approval.
            if PRODUCTION_APPROVED:

                # Confirm that production deployment is permitted.
                print(f"{PROJECT_NAME} is eligible for production deployment.")

            # Handle missing production approval.
            else:

                # Explain why production deployment is blocked.
                print("Production deployment blocked: additional approval required.")

    # Handle failed testing or security verification.
    else:

        # Identify which deployment requirements have not been satisfied.
        if not TESTS_PASSED and not SECURITY_VERIFIED:

            # Report both failed requirements.
            print(
                "Deployment blocked: testing and security verification have not passed.")

        # Handle failed testing only.
        elif not TESTS_PASSED:

            # Report the failed testing requirement.
            print("Deployment blocked: project testing has not passed.")

        # Handle failed security verification only.
        elif not SECURITY_VERIFIED:

            # Report the failed security requirement.
            print("Deployment blocked: security verification has not passed.")

# Handle an unrecognized deployment environment.
else:

    # Report the invalid environment.
    print(
        f"Deployment blocked: '{DEPLOYMENT_ENVIRONMENT}' is not a recognized environment.")


# ========================================================================================
# AUTHOR: ESERU JOHN PAUL
# ========================================================================================
