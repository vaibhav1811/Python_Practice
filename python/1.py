# =============================================================================
# VIRTUAL ENVIRONMENT IN PYTHON
# =============================================================================

# WHY DO WE NEED A VIRTUAL ENVIRONMENT?
# - Isolates project dependencies from the global Python installation
# - Allows different projects to use different versions of the same package
# - Prevents version conflicts between projects
# - Makes it easier to share code without including system-wide dependencies
# - Clean way to manage project-specific packages

# -----------------------------------------------------------------------------
# HOW TO CREATE A VIRTUAL ENVIRONMENT:
# -----------------------------------------------------------------------------
# 1. Open terminal/command prompt
# 2. Navigate to your project folder
# 3. Run: python -m venv myenv        (myenv is the name you choose)
#
# On Windows: python -m venv venv
# On Mac/Linux: python3 -m venv venv

# -----------------------------------------------------------------------------
# HOW TO ACTIVATE A VIRTUAL ENVIRONMENT:
# -----------------------------------------------------------------------------
# On Windows (Command Prompt):
#   myenv\Scripts\activate
#
# On Windows (PowerShell):
#   myenv\Scripts\Activate
#
# On Mac/Linux (bash/zsh):
#   source myenv/bin/activate

# After activation, you'll see the environment name in your terminal:
# (myenv) C:\Users\YourName\project>

# -----------------------------------------------------------------------------
# HOW TO DEACTIVATE:
# -----------------------------------------------------------------------------
# Simply run: deactivate

# -----------------------------------------------------------------------------
# HOW TO INSTALL PACKAGES IN VIRTUAL ENVIRONMENT:
# -----------------------------------------------------------------------------
# pip install package_name      (e.g., pip install requests)
# pip freeze > requirements.txt (to save dependencies)
# pip install -r requirements.txt (to install from file)

# =============================================================================
# SWAP OF TWO VARIABLES USING A TEMPORARY VARIABLE
# =============================================================================
x= 5
y = 10 

temp = x
x=y 
y = temp 

print("The value of x after swapping: ", x)
print("The value of y after swapping: ", y)