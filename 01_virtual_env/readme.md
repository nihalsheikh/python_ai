# Virtual Environment

## \*ALWAYS WORK IN A VIRTAUL ENVIRONMENT

### Steps to create virtual env: TRADITIONAL WAY

1. Make a new folder for where you'll be creating your project
   <br>

2. Make sure python is installed

   - type `python3 --version` to check python installed version
     <br>

3. After checking intallation, the following cmd is used to create virtual env

   ```
   python3 -m venv .venv
   ```

   - **.venv** here is the name of the Virtual Env, you can name it anything else you want
   - Also keep in mind that, we used `.` _dot symbol_ to make it hidden

<br>

4.  After executing the above cmd we have successfully created a virtual env, but not activate it
    To activate our virtual env, type the following cmd in terminal:

    - For **Linux**: type

    ```
    	source .venv/bin/activate
    ```

    - For **Windows**: type

    ```
    .\.venv\Scripts\activate
    ```

    - To **Deactivate**, simply type: `deactivate` in terminal

<br>

5.  To check if you successfully activated the Virtual Env, check for this in your terminal:
    <br>
    ![Virtaul Env Terminal Image](image.png)
    <br>
    - You can see on the right side of the termnal path line, that virtaul env is activated
      (this can be different for some device depending on the terminal configuration)

<br>

6. Installing Other Python packages
   - To download project specific python packages make a new file called `_requirements.txt_`
     <br>
   - Inside this file, write all the python package names with their version along with them as follows: `package_name==version`
     flask==3.0.0
     requests=2.31.0
     <br>
   - After writing all that, type the following cmd to install all of them at once:
   ```
   pip install -r requirements.txt
   ```
