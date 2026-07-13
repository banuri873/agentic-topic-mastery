# Step-by-Step Guide to create Client ID and Secret in Google Cloud Console

This guide walks through setting up Google APIs with OAuth 2.0 authentication for n8n automation workflows.

<details>
<summary><strong>Step 1: Google Cloud Project Setup</strong></summary>

### Create a New Project

- Log in to the <a href="https://console.cloud.google.com" target="_blank">Google Cloud Console</a>

- Click on the **Select a project** dropdown at the top of the page.

      ![Create a new project in Google Cloud Console](https://s3.ap-south-1.amazonaws.com/new-assets.ccbp.in/frontend/loading-data/niat-course-projects/n8n%20doc%20img%208.png

  )

- Select **New Project**.

      ![Create a new project in Google Cloud Console](https://s3.ap-south-1.amazonaws.com/new-assets.ccbp.in/frontend/loading-data/niat-course-projects/n8n%20doc%20img%209.png

  )

- Enter a project name and select the location.
- Click **Create**.

      ![Create a new project in Google Cloud Console](https://s3.ap-south-1.amazonaws.com/new-assets.ccbp.in/frontend/loading-data/niat-course-projects/n8n%20doc%20img%2010.png

  )

- Now select the project you've created in the dropdown before proceeding.

  ![Enable Required APIs](https://s3.ap-south-1.amazonaws.com/new-assets.ccbp.in/frontend/loading-data/niat-course-projects/n8n%20doc%20img%2011.png)

### Enable Required APIs

- In the Google Cloud Console, navigate to **APIs & Services** > **Library**.

      ![Enable Required APIs](https://s3.ap-south-1.amazonaws.com/new-assets.ccbp.in/frontend/loading-data/niat-course-projects/n8n%20doc%20img%2012.png

  )

- Search for the specific Google API you need (`Gmail`, `Sheets`, `Drive`, `Calendar`, etc.).
- Click on the API from the results.

      ![Enable Required APIs](https://s3.ap-south-1.amazonaws.com/new-assets.ccbp.in/frontend/loading-data/niat-course-projects/n8n%20doc%20img%2013.png

  )

- Click the **Enable** button.

  ![Enable Required APIs](https://s3.ap-south-1.amazonaws.com/new-assets.ccbp.in/frontend/loading-data/niat-course-projects/n8n%20doc%20img%2014.png)

- Similarly searching and enabling Google Drive API.

  ![Enable Required APIs](https://s3.ap-south-1.amazonaws.com/new-assets.ccbp.in/frontend/loading-data/niat-course-projects/8.png)

  ![Enable Required APIs](https://s3.ap-south-1.amazonaws.com/new-assets.ccbp.in/frontend/loading-data/niat-course-projects/9.png)

    <MultiLineWarning text="Important">
    Some integrations need additional APIs:  
    - **Google Docs/Sheets/Slides** → Also enable **Google Drive API**  
    - **Google Vertex AI** → Also enable **Cloud Resource Manager API**  
    - **Google Perspective** → Requires separate access request  
    - **Google Ads** → Requires Developer Token  
    </MultiLineWarning>

</details>

<details>
<summary><strong>Step 2: OAuth 2.0 Configuration</strong></summary>
### OAuth Consent Screen Setup
- Go to **APIs & Services** > **OAuth consent screen**.

    ![Configure OAuth Consent Screen](https://s3.ap-south-1.amazonaws.com/new-assets.ccbp.in/frontend/loading-data/niat-course-projects/10.png
    )

- Click **Get Started**.

  ![Configure OAuth Consent Screen](https://s3.ap-south-1.amazonaws.com/new-assets.ccbp.in/frontend/loading-data/niat-course-projects/11.png)

- You will be redirected to **Project Configuration** page.
- Fill in the information: - APP Inforamtion:Enter an APP name and select mail drom the dropdown list.
  ![Configure OAuth Consent Screen](https://s3.ap-south-1.amazonaws.com/new-assets.ccbp.in/frontend/loading-data/niat-course-projects/12.png)

      - Audience : Make sure to palce audience as **external**.

      ![Configure OAuth Consent Screen](https://s3.ap-south-1.amazonaws.com/new-assets.ccbp.in/frontend/loading-data/niat-course-projects/13.png

  )

      - Contact Inforamtion: Your email address

      ![Configure OAuth Consent Screen](https://s3.ap-south-1.amazonaws.com/new-assets.ccbp.in/frontend/loading-data/niat-course-projects/14.png

  )

      - Finish: Read the Google API services user data policy and tick the check box and click on **Continue** and then click on **Create**.

      ![Configure OAuth Consent Screen](https://s3.ap-south-1.amazonaws.com/new-assets.ccbp.in/frontend/loading-data/niat-course-projects/15.png

  )

### Configure Branding and Domains.

- In the left menu, you can select **Branding** to add an app logo.

  ![Configure OAuth Consent Screen](https://s3.ap-south-1.amazonaws.com/new-assets.ccbp.in/frontend/loading-data/niat-course-projects/16.png)

- Under **Authorized domains**, click **Add domain**:
  - Add `ccbp.in` (your n8n instance domain)
- Add the user Mail ID in **Developer Contact Inforamtion** section and click on **save**.

  ![Configure OAuth Consent Screen](https://s3.ap-south-1.amazonaws.com/new-assets.ccbp.in/frontend/loading-data/niat-course-projects/17.png)

- Click **Save** at the bottom.

### Create OAuth 2.0 Credentials

- Navigate to **APIs & Services** > **Credentials**.

  ![Create OAuth Client ID](https://s3.ap-south-1.amazonaws.com/new-assets.ccbp.in/frontend/loading-data/niat-course-projects/18.png)

- Click ** Create Credentials** > **OAuth client ID**.

  ![Create OAuth Client ID](https://s3.ap-south-1.amazonaws.com/new-assets.ccbp.in/frontend/loading-data/niat-course-projects/19.png)

- Select **Web application** as the application type.

  ![Create OAuth Client ID](https://s3.ap-south-1.amazonaws.com/new-assets.ccbp.in/frontend/loading-data/niat-course-projects/20.png)

- Update the **Name** to something recognizable (e.g., "n8n Automation").

  ![Create OAuth Client ID](https://s3.ap-south-1.amazonaws.com/new-assets.ccbp.in/frontend/loading-data/niat-course-projects/21.png)

- Under **Authorized redirect URIs**, click ** ADD URI**: - Add `https://workflow.ccbp.in/rest/oauth2-credential/callback`

      ![Create OAuth Client ID](https://s3.ap-south-1.amazonaws.com/new-assets.ccbp.in/frontend/loading-data/niat-course-projects/23.png

  )

- Click **Create**.
- You can get the URL from the N8N while creating a **New Credential**.

  ![Create OAuth Client ID](https://s3.ap-south-1.amazonaws.com/new-assets.ccbp.in/frontend/loading-data/niat-course-projects/22.png)

<MultiLineNote> A pop-up will show your **Client ID** and **Client Secret**. Copy both of these immediately and save them securely. You will need them for n8n.
</MultiLineNote>

![Create OAuth Client ID](https://s3.ap-south-1.amazonaws.com/new-assets.ccbp.in/frontend/loading-data/niat-course-projects/24.png)

</details>
<details>
<summary><strong>Step 3: Publish Your App (Important!)</strong></summary>
### Publishing the app
- Go back to **APIs & Services** > **OAuth consent screen** in the Google Cloud Console.
  
  ![Sign in with Google and grant permissions](https://s3.ap-south-1.amazonaws.com/new-assets.ccbp.in/frontend/loading-data/niat-course-projects/25.png
)

- Select **Audience**.

![Sign in with Google and grant permissions](https://s3.ap-south-1.amazonaws.com/new-assets.ccbp.in/frontend/loading-data/niat-course-projects/26.png)

- Under **Publishing status**, you will see "Testing".
- Click the **Publish App** button.

  ![Sign in with Google and grant permissions](https://s3.ap-south-1.amazonaws.com/new-assets.ccbp.in/frontend/loading-data/niat-course-projects/27.png)

- Confirm the publication.

  ![Sign in with Google and grant permissions](https://s3.ap-south-1.amazonaws.com/new-assets.ccbp.in/frontend/loading-data/niat-course-projects/28.png)

<MultiLineNote> Publishing your app moves it from "Testing" to "Production." This is crucial to prevent your authentication tokens from expiring every 7 days and removes the "unverified app" warning for authorized users. </MultiLineNote>

    ![Sign in with Google and grant permissions](https://s3.ap-south-1.amazonaws.com/new-assets.ccbp.in/frontend/loading-data/niat-course-projects/29.png)

</details>

<details>
<summary><strong>Step 4: n8n Integration Setup</strong></summary>
### Add OAuth2 Credential in n8n
- Open your n8n workflow.
- Add a  node (e.g., **Google Sheets Trigger**).
- In the **Credentials** dropdown, select **Create New Credential**.
- This will open the credential creation dialog.
- Select **OAuth2** authentication.
- Copy the **OAuth Redirect URL** shown here (it should be like `https://workflow.ccbp.in/rest/oauth2-credential/callback`). Go back to your Google Console (Step 2) and paste this into the **Authorized redirect URIs** field.
- Fill in the credential details in n8n:
    - **Client ID**: (Paste from Google Cloud)
    - **Client Secret**: (Paste from Google Cloud)
    
    ![Create new OAuth2 credential in n8n](https://s3.ap-south-1.amazonaws.com/new-assets.ccbp.in/frontend/loading-data/niat-course-projects/1.png
)

- Click **Sign in with Google**.

  ![Create new OAuth2 credential in n8n](https://s3.ap-south-1.amazonaws.com/new-assets.ccbp.in/frontend/loading-data/niat-course-projects/Img_n8n_2.png)

- A new browser window will open.
- Select your Gmail account.

  ![Create new OAuth2 credential in n8n](https://s3.ap-south-1.amazonaws.com/new-assets.ccbp.in/frontend/loading-data/niat-course-projects/Img_n8n_3.png)

- You may see a "Google hasn't verified this app" warning. Click **Advanced**.

  ![Create new OAuth2 credential in n8n](https://s3.ap-south-1.amazonaws.com/new-assets.ccbp.in/frontend/loading-data/niat-course-projects/01825.png)

- Click **Go to ccbp (unsafe)**.

      ![Create new OAuth2 credential in n8n](https://s3.ap-south-1.amazonaws.com/new-assets.ccbp.in/frontend/loading-data/niat-course-projects/00145.png

  )

- Review the permissions and click **Select all** to grant all necessary permissions.

  ![Create new OAuth2 credential in n8n](https://s3.ap-south-1.amazonaws.com/new-assets.ccbp.in/frontend/loading-data/niat-course-projects/Img_n8n_6.png)

- Click **Continue** or **Allow**.
- You will be redirected back to n8n. Click **Save** to store the credential.

  ![Sign in with Google and grant permissions](https://s3.ap-south-1.amazonaws.com/new-assets.ccbp.in/frontend/loading-data/niat-course-projects/Img_n8n_7.png)

</details>

<details>
<summary><strong>Common Issues and Solutions</strong></summary><br>
* **Issue:** `Google hasn't verified this app` warning
    * **Solution:** This is normal during testing. Click **Advanced** > **Go to (unsafe)**. For a permanent fix, publish your app (Step 4) or submit it for Google's verification process if it's a public-facing app.
* **Issue:** `Access blocked: [App's] request is invalid`
    * **Solution:** This often happens if the app is still in "Testing" mode and you are trying to authenticate with a Google account that is not listed as a **Test User** in the OAuth Consent Screen. Add the user's email to the "Test Users" list or publish the app (Step 4).
</details>

<details>
    <summary><strong>Supported Google APIs</strong></summary><br>
    
    This setup process applies to all Google APIs including:  
    
    - Gmail API  
    - Google Sheets API  
    - Google Drive API  
    - Google Calendar API  
    - Google Forms API  
    - YouTube Data API  
    - Google Maps API  
    - Cloud Vision API  
    - Google Translate API  
    - And many more  
    
    </details>

<details>
<summary><strong>Resources</strong></summary>

- <a href="https://docs.n8n.io/integrations/builtin/credentials/google/service-account/" target="_blank">n8n Documentation</a>
- <a href="https://console.cloud.google.com" target="_blank">Google Cloud Console</a>
- <a href="https://developers.google.com/identity/protocols/oauth2/scopes" target="_blank">OAuth 2.0 Scopes for Google APIs</a>

</details>
