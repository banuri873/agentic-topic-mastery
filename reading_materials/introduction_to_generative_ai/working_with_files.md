# Working with Files

In the previous unit, we explored Generative AI capabilities like web search, deep research, and working with voice. In this unit, we are going to explore how Gen AI can help us work with files such as PDFs, images, videos, and more.

Think about the number of different types of files you work with in a week: PDFs, Word documents, PowerPoint presentations, Excel sheets, photos, videos, and voice notes. Whether you realize it or not, it's likely a lot more than we observe, and we often switch between these formats without even thinking twice.

Now, let’s consider this scenario:
Imagine you're preparing for exams, and you have a 50-60 page PDF, but you don't know where to start. Or maybe you’re looking at a complex Excel sheet full of rows and columns and wondering how to make sense of it. Perhaps you just need to extract critical information from a document, but it takes too long because you need to read through everything, line by line, understand it, and then start working with that data.

## Leading AI Providers

- **Gemini**
- **Claude**
- **Grok**

Modern LLMs can work with various file types like PDFs, Excel sheets, audio recordings, videos, and presentations. They can:

- Extract data from documents
- Summarize key points
- Analyze and visualize data

They can look at the files and help us understand what's in them, just like having a knowledgeable friend who can see everything.

## Understanding the Power of Generative AI

AI models like Gemini, Claude, and Llama are designed to analyze different file types, helping users:

- **Compare and analyze data:**  
  Combining or analyzing information from files and documents to create something new: - Understand and visualize the data - Compare two documents - Analyze trends over time

- **Extract data:**  
  Pulling out specific information from a document or spreadsheet: - Find a topic inside a document - Extract specific sections of a document - Get key quotes or important lines

- **Understand and Reformat information:**  
  Reshaping information from documents without changing its essence: - Give feedback on what’s written - Summarize the main points - Rewrite in a new style or tone - Turn a presentation into a document

## 1. Working with Image Files

### Food & Nutrition Advice:\*\*

<details>

<summary>**Example 1  ** </summary>
>AI can look at food pictures and figure out things like how many calories and how much protein the food has. This helps people who want to track their eating habits or plan healthy meals.

> **Image **  
> <a href="https://s3.ap-south-1.amazonaws.com/new-assets.ccbp.in/frontend/loading-data/niat_static/niat_coding_questionscalory-count_iyz5to.jpg" target="_blank"> https://s3.ap-south-1.amazonaws.com/new-assets.ccbp.in/frontend/loading-data/niat_static/niat_coding_questionscalory-count_iyz5to.jpg
> <br>

> **Prompt**

> ```
> How many calories and how much protein does this food contain?
> ```

</details>

<details>

<summary>**Example 2  ** </summary>
>AI can provide a fun and lighthearted review of food images. This could be used in a casual context where the user wants both a rating and some humorous or constructive feedback.

> **Image **
> <a href= " https://s3.ap-south-1.amazonaws.com/new-assets.ccbp.in/frontend/loading-data/niat_static/niat_coding_questionsmess-food_uzcnxy.jpg" target="_blank">https://s3.ap-south-1.amazonaws.com/new-assets.ccbp.in/frontend/loading-data/niat_static/niat_coding_questionsmess-food_uzcnxy.jpg
> <br>

> **Prompt**

> ```
> Rate this mess food out of 10 and roast it gently
> ```

</details>

<details>

<summary>**Example 3  ** </summary>
>AI can analyze an image of ingredients and suggest recipes based on what’s available. This is useful for people trying to eat healthier or reduce food waste by using up what they already have.

> **Image **
> <a href="https://s3.ap-south-1.amazonaws.com/new-assets.ccbp.in/frontend/loading-data/niat_static/niat_coding_questionsfood-ingrediants_wyffqi%20eg%203.jpg" target="_blank"> https://s3.ap-south-1.amazonaws.com/new-assets.ccbp.in/frontend/loading-data/niat_static/niat_coding_questionsfood-ingrediants_wyffqi%20eg%203.jpg
> <br>

> **Prompt**

> ```
> Generate a healthy recipe using these available ingredients
> ```

</details>

### Agriculture & Plant Advice\*\*

Generative AI can help us analyze photos of plants, soil, and farming conditions to provide insights

<details>

<summary>**Example 1  ** </summary>
>AI can analyze soil images to determine the type of soil and assess its suitability for plant growth. This helps gardeners, farmers, or anyone interested in gardening understand their soil conditions before planting.

> **Image **
> <a href="https://s3.ap-south-1.amazonaws.com/new-assets.ccbp.in/frontend/loading-data/niat_static/niat_coding_questionsSandy-Soil_p84khk%20eg%201.jpg" target="_blank"> https://s3.ap-south-1.amazonaws.com/new-assets.ccbp.in/frontend/loading-data/niat_static/niat_coding_questionsSandy-Soil_p84khk%20eg%201.jpg
> <br>

> **Prompt**

> ```
> What type of soil is this? Is it suitable for growing plants?
> ```

</details>
<details>

<summary>**Example 2 ** </summary>
>AI can identify plant diseases from images, offering potential diagnoses and treatment suggestions. This is crucial for gardeners and farmers who want to manage plant health without needing to consult experts for every issue.

> **Image **  
> <a href=" https://s3.ap-south-1.amazonaws.com/new-assets.ccbp.in/frontend/loading-data/niat_static/niat_coding_questionssick-tomato_atbuje%20eg%202.jpg" target="_blank"> https://s3.ap-south-1.amazonaws.com/new-assets.ccbp.in/frontend/loading-data/niat_static/niat_coding_questionssick-tomato_atbuje%20eg%202.jpg
> <br>

> **Prompt**

> ```
> Identify the plant disease from this image - what's wrong and how to treat it?
> ```

</details>


<MultiLineQuickTip>
ChatGPT has some free-tier limits for uploading files Try using Gemini, Claude, or Llama
</MultiLineQuickTip>

###Money & Budget\*\*
Generative AI can analyze financial documents and help youmanage your money better

<details>

<summary>**Example ** </summary>
>AI can analyze transaction data from images and categorize spending (e.g., groceries, entertainment, bills). It helps individuals track their financial habits and find areas to save money.

> **Image **
> <a href="https://s3.ap-south-1.amazonaws.com/new-assets.ccbp.in/frontend/loading-data/niat-course-projects/expenses_xfpxat.png" target="_blank"> https://s3.ap-south-1.amazonaws.com/new-assets.ccbp.in/frontend/loading-data/niat-course-projects/expenses_xfpxat.png
> <br>

> **Prompt**

> ```
> I have uploaded an image of my transaction list. Can you help me create spending categories based on it and let me know where I am spending the most?
> ```

</details>

### Health & Medicine Help\*\*

Gen AI can provide basic information about medicines and health

<details>

<summary>**Example 1 ** </summary>
>AI can interpret handwritten or typed prescriptions and explain what the doctor has prescribed. It helps patients understand medical instructions more clearly, especially when the prescription is unclear or in medical terminology.

> **Image **  
> <a href=" https://s3.ap-south-1.amazonaws.com/new-assets.ccbp.in/frontend/loading-data/niat_static/niat_coding_questionsprescription_tighhc%20eg%201.webp" target="_blank"> https://s3.ap-south-1.amazonaws.com/new-assets.ccbp.in/frontend/loading-data/niat_static/niat_coding_questionsprescription_tighhc%20eg%201.webp
> <br>

> **Prompt**

> ```
> This is the prescription i got from Doctor. I am not able to understand. What does this say?
> ```

</details>

<details>

<summary>**Example 2 ** </summary>
>AI can identify over-the-counter medications from images and provide details about their uses, including what symptoms they treat. This helps users make informed decisions about their health treatments.
>**Image **
<a href=" https://s3.ap-south-1.amazonaws.com/new-assets.ccbp.in/frontend/loading-data/niat_static/niat_coding_questionscofsils-cough-lozenges-500x500_vdwlk3.webp" target="_blank"> https://s3.ap-south-1.amazonaws.com/new-assets.ccbp.in/frontend/loading-data/niat_static/niat_coding_questionscofsils-cough-lozenges-500x500_vdwlk3.webp
<br>

> **Prompt**

> ```
> What is this tablet used for?
> ```

</details>

---

### Use Cases Across Industries for Working with Image-Related Files

**For Doctors & Healthcare Professionals**

<details>

<summary>** Example 1 ** </summary>

> **Image **
> <a href="https://s3.ap-south-1.amazonaws.com/new-assets.ccbp.in/frontend/loading-data/niat_static/niat_coding_questionsx-ray_poqodn.jpg" target="_blank"> https://s3.ap-south-1.amazonaws.com/new-assets.ccbp.in/frontend/loading-data/niat_static/niat_coding_questionsx-ray_poqodn.jpg
> <br>

> **Prompt**

> ```
> Look at this X-ray image and identify any unusual or abnormal features you notice
> ```

</details>

<details>

<summary> ** Example 2 ** </summary>

> **Image **
> <a href=" https://s3.ap-south-1.amazonaws.com/new-assets.ccbp.in/frontend/loading-data/niat_static/niat_coding_questionsskin-condition_ykadzv.png" target="_blank"> https://s3.ap-south-1.amazonaws.com/new-assets.ccbp.in/frontend/loading-data/niat_static/niat_coding_questionsskin-condition_ykadzv.png
> <br>

> **Prompt**

> ```
> What could be the cause of this skin condition, and what are the possible diagnoses?
> ```

</details>

#### **Teachers & Education Professionals**

<details>

<summary>**Example 1 ** </summary>

> **Image **  
> <a href="https://s3.ap-south-1.amazonaws.com/new-assets.ccbp.in/frontend/loading-data/niat_static/niat_coding_questionsdiagram_xi0jyn.jpg" target="_blank"> https://s3.ap-south-1.amazonaws.com/new-assets.ccbp.in/frontend/loading-data/niat_static/niat_coding_questionsdiagram_xi0jyn.jpg
> <br>

> **Prompt**

> ```
> How can we explain this diagram in simple terms?
> ```

</details>

<details>

<summary>**Example 2 ** </summary>

> **Image **
> <a href="https://s3.ap-south-1.amazonaws.com/new-assets.ccbp.in/frontend/loading-data/niat_static/niat_coding_questionsflow-diagram_vmavsj.jpg" target="_blank">https://s3.ap-south-1.amazonaws.com/new-assets.ccbp.in/frontend/loading-data/niat_static/niat_coding_questionsflow-diagram_vmavsj.jpg
> <br>

> **Prompt**

> ```
> This is the flow diagram of the water cycle submitted by the student. Please evaluate it and provide feedback
> ```

</details>

#### **For Artists & Creative Professionals**

<details>

<summary>**Example 1 ** </summary>

> **Image **
> <a href="https://s3.ap-south-1.amazonaws.com/new-assets.ccbp.in/frontend/loading-data/niat_static/niat_coding_questionsfashion_design_wab0ko.jpg" target="_blank"> https://s3.ap-south-1.amazonaws.com/new-assets.ccbp.in/frontend/loading-data/niat_static/niat_coding_questionsfashion_design_wab0ko.jpg
> <br>

> **Prompt**

> ```
> Look at this fashion design and suggest fabrics and colors that would work well with it
> ```

</details>

<details>

<summary>**Example 2 ** </summary>

> **Image **
> <a href="https://s3.ap-south-1.amazonaws.com/new-assets.ccbp.in/frontend/loading-data/niat_static/niat_coding_questionsfashion-show_hkxtxr.jpg" target="_blank"> https://s3.ap-south-1.amazonaws.com/new-assets.ccbp.in/frontend/loading-data/niat_static/niat_coding_questionsfashion-show_hkxtxr.jpg
> <br>

> **Prompt**

> ```
> What style trends can we see in this fashion show?
> ```

</details>

####** For Software/Tech Professionals**

<details>

<summary>**Converting Design Mockups to Code** </summary>

> **Image **
> <a href="https://s3.ap-south-1.amazonaws.com/new-assets.ccbp.in/frontend/loading-data/niat-course-projects/software.jpg" target="_blank"> https://s3.ap-south-1.amazonaws.com/new-assets.ccbp.in/frontend/loading-data/niat-course-projects/software.jpg
> <br>

> **Prompt**

> ```
> Can you build a website similar to the given design mock-up
> ```

</details>

**AI is expanding across various domains**

- Education
- Healthcare
- Finance
- Entertainment
- Manufacturing
- Logistics

## 2. Working with Audio & Video Files

<a href="https://aistudio.google.com" target="_blank"> https://aistudio.google.com - (use Gemini for audio and video)

<details>

<summary>**Lyrics Extraction and Translation  ** </summary>

> **Audio.mp3 **  
> <a href="https://s3.ap-south-1.amazonaws.com/new-assets.ccbp.in/frontend/loading-data/niat_static/niat_coding_questionswhistle_znbdxs.mp3" target="_blank"> https://s3.ap-south-1.amazonaws.com/new-assets.ccbp.in/frontend/loading-data/niat_static/niat_coding_questionswhistle_znbdxs.mp3 </a>

<br>

> **Prompt**

> ```
> Extract lyrics from this song. Can you translate these lyrics into Telugu?
> ```

</details>

<details>

<summary>**Teaching Professionals - Creating FAQs ** </summary>

> **Audio.mp3 **
> <a href="https://s3.ap-south-1.amazonaws.com/new-assets.ccbp.in/frontend/loading-data/niat_static/niat_coding_questionsmock-discussion_vbrniy.mp3" target="_blank"> https://s3.ap-south-1.amazonaws.com/new-assets.ccbp.in/frontend/loading-data/niat_static/niat_coding_questionsmock-discussion_vbrniy.mp3 </a>
> <br>

> **Prompt**

> ```
> Identify student questions and create an FAQ based on this class discussion
> ```

</details>

<details>

<summary>**Lawyers - Summary on Court Hearing** </summary>

> **Audio.mp3 **
> <a href="https://s3.ap-south-1.amazonaws.com/new-assets.ccbp.in/frontend/loading-data/niat_static/niat_coding_questionscourt_avlask.mp3" target="_blank"> https://s3.ap-south-1.amazonaws.com/new-assets.ccbp.in/frontend/loading-data/niat_static/niat_coding_questionscourt_avlask.mp3 </a>
> <br>

> **Prompt**

> ```
> Sum up the main points made by each side during this court hearing
> ```

</details>

### Use Cases Across Industries

**Podcast Analysis:** Extract key insights from business podcasts  
**Interview Processing:** Quickly identify important questions  
**Meeting Minutes:** Transform recorded meetings into actionable summaries

## 3. Working with Excel & CSV Data Files

Gen AI can help us understand what the data means and find specific information without getting confused

You can do either in chatgpt or gemini

#### Understanding Your Data

[Download this sheet in xlsx format and then upload it in Gemini]

<details>

<summary>**Individuals - Personal Finance Analysis** </summary>

> **expenses.xlsx**  
> <a href="https://s3.ap-south-1.amazonaws.com/new-assets.ccbp.in/frontend/loading-data/niat_static/niat_coding_questionsexpenses.xlsx" target="_blank"> https://s3.ap-south-1.amazonaws.com/new-assets.ccbp.in/frontend/loading-data/niat_static/niat_coding_questionsexpenses.xlsx </a>
> <br>

> **Prompt**

> ```
> I have date, title, and spending data. How much am I spending on average per week?
> ```

</details>

<details>

<summary>**Students - Personal Finance Analysis** </summary>

> **expenses.xlsx**
> <a href="https://s3.ap-south-1.amazonaws.com/new-assets.ccbp.in/frontend/loading-data/niat_static/niat_coding_questionsgoa-trip-expenses.xlsx" target="_blank"> https://s3.ap-south-1.amazonaws.com/new-assets.ccbp.in/frontend/loading-data/niat_static/niat_coding_questionsgoa-trip-expenses.xlsx </a>
> <br>

> **Prompt**

> ```
> We 8 friends went to Goa and spent ₹54,700 in total. Who owes whom what?
> ```

</details>

<details>

<summary>**Students - Academic Performance Analysis** </summary>

> **semester_grades.xlsx**
> <a href="https://s3.ap-south-1.amazonaws.com/new-assets.ccbp.in/frontend/loading-data/niat_static/niat_coding_questionssubjects.xlsx" target="_blank"> https://s3.ap-south-1.amazonaws.com/new-assets.ccbp.in/frontend/loading-data/niat_static/niat_coding_questionssubjects.xlsx </a>
> <br>

> **Prompt**

> ```
> Compare my performance across different exams and identify areas for improvement
> ```

</details>

<details>

<summary>**Library Records Analysis** </summary>

> **library_records.csv**
> <a href="https://s3.ap-south-1.amazonaws.com/new-assets.ccbp.in/frontend/loading-data/niat_static/niat_coding_questionsengineering_library_data_oham6l.csv" target="_blank"> https://s3.ap-south-1.amazonaws.com/new-assets.ccbp.in/frontend/loading-data/niat_static/niat_coding_questionsengineering_library_data_oham6l.csv </a>
> <br>

> **Prompt**

> ```
> Which books are borrowed the most, and what are the most popular genres?
> ```

</details>

<details>

<summary>**Teachers - Student Performance Analysis** </summary>

> **feedback_surveys.csv**
> <a href="https://s3.ap-south-1.amazonaws.com/new-assets.ccbp.in/frontend/loading-data/niat_static/niat_coding_questionsstudent_feedback_ejocen.csv" target="_blank"> https://s3.ap-south-1.amazonaws.com/new-assets.ccbp.in/frontend/loading-data/niat_static/niat_coding_questionsstudent_feedback_ejocen.csv </a>
> <br>

> **Prompt**

> ```
> Analyze student satisfaction ratings and identify improvement areas
> ```

</details>

## 4. Working with Files across Domains

[Download this sheet in xlsx format and then upload it in Gemini]

<details>

<summary>**Exam scores Analysis** </summary>

> **exam_scores.xlsx**  
> <a href="https://s3.ap-south-1.amazonaws.com/new-assets.ccbp.in/frontend/loading-data/niat_static/niat_coding_questionsstudents-data.xlsx" target="_blank"> https://s3.ap-south-1.amazonaws.com/new-assets.ccbp.in/frontend/loading-data/niat_static/niat_coding_questionsstudents-data.xlsx </a>
> <br>

> **Prompt**

> ```
> Pull out all students who scored above 85% Mathematics
> ```

</details>

<details>

<summary>**Teachers - Student Performance Analysis** </summary>

> **student_performance.xlsx**
> <a href="https://s3.ap-south-1.amazonaws.com/new-assets.ccbp.in/frontend/loading-data/niat_static/niat_coding_questionsstudents-data.xlsx" target="_blank"> https://s3.ap-south-1.amazonaws.com/new-assets.ccbp.in/frontend/loading-data/niat_static/niat_coding_questionsstudents-data.xlsx </a>
> <br>

> **Prompt**

> ```
> Can you analyze this grade sheet and give me a summary of the class’s performance?
> ```

</details>

<details>

<summary>**Sales - Data analysis** </summary>

> **sales_data.xlsx**
> <a href="https://s3.ap-south-1.amazonaws.com/new-assets.ccbp.in/frontend/loading-data/niat_static/niat_coding_questionssales-data.xlsx" target="_blank"> https://s3.ap-south-1.amazonaws.com/new-assets.ccbp.in/frontend/loading-data/niat_static/niat_coding_questionssales-data.xlsx </a>
> <br>

> **Prompt**

> ```
> Can you analyze this sales data and tell me the stats over the months?
> ```

</details>

## 5. Working with Text Documents/PDFs

<details>

<summary> **Understanding YouTube Transcripts** </summary>

> **GenerativeAI Youtube Transcript.txt**  
> Meet Emma, a graphic designer working on a new project. One day, her colleague mentions a tool that helps create designs, images, and text using AI. Intrigued, Emma wonders how AI can create something from scratch. Her curiosity grows, and she decides to dive deeper into this new technology called Generative AI. Generative AI refers to a type of artificial intelligence designed to create new content, such as text, images, music, and videos. Unlike traditional AI, which analyzes or categorizes data, generative AI produces original content based on patterns learned from vast datasets. Essentially, it generates new, unique material. These models are often trained on large amounts of data and use sophisticated algorithms to mimic human creativity. Tools like ChatGPT or DALI can create art, write essays or simulate conversations by generating outputs based on user prompts Generative AI has a wide range of applications Content creation Tools like GPT generate text blog posts stories and essays from simple prompts Art and design AI models such as DALI generates unique images and designs based on text descriptions transforming creativity in art Music and Audio AI can compose music or replicate voices, offering new possibilities for musicians and audio engineers. Healthcare Generative AI simulates disease progression or creates synthetic medical data, helping doctors gain faster insight and knowledge. Let's take image generation as an example to explain how generative AI works. Data Collection and Learning AI models like DALI are trained on large datasets of images paired with text descriptions. These datasets teach the model to recognize different objects, colors, styles, and how to associate text with corresponding images. The more data the AI learns from, the better it can generate accurate and diverse images based on user prompts. Neural Networks and Transformers When Emma inputs a prompt like a cat wearing sunglasses, the transformer model processes the text, recognizing words like cat and sunglasses, and links them to images it learn from during training. Transformers help the AI decide how to combine these elements into a coherent image Tokens and context The text input such as a cat wearing sunglasses is split into smaller parts called tokens The AI processes each token and understands their relationship. For instance, it knows the sunglasses should be placed on the cat, creating a contextually accurate image. Feedback mechanism Generative AI models improve through feedback. After generating an image, users provide feedback on the accuracy or quality of the output. If Emma's generated image shows the sunglasses floating beside the cat, she can mark it as incorrect. The model uses this feedback to improve future image generations. Reinforcement Learning Reinforcement learning further enhances the AI's ability. The model is rewarded when it generates accurate images and corrected when it makes mistakes. For example, when Emma describes a sunset and the AI produces a vibrant sunset image, it receives positive reinforcement. Over time, this method refines the model's ability to generate better images. Data Science and AI Models Data scientists curate the training data and define the parameters that help the AI generate accurate images The more varied the dataset the more versatile the AI becomes in generating diverse types of content Advanced models use billions of parameters which are settings that guide the AI in processing data and generating outputs. Generating original content Once trained, the model can generate original images. For example, Emma might describe a futuristic cityscape, and the AI would produce a unique image based on what it learned. The generated image isn't just a copy of past data, but an entirely new creation, showcasing the AI's ability to combine learned patterns and creativity. Now let's have a quick fun quiz on what we have learned so far. What does generative AI primarily do? A. Analyze data B. Generate new content C. Store data Make sure to let us know your answer in the comment section below for a chance to win an Amazon voucher. If you are interested in learning AI, then make sure to check out Simply Learn's Generative AI program in association with top universities. We hope that you enjoyed this video and found it informative and exciting. If yes, then we would appreciate a thumbs up, a gentle reminder to get subscribed to Simply Learn, and click that bell icon to never miss any updates from Simply Learn.

<br>

> **Prompt**

> ```
> What is this transcript about? What are the key points discussed?
> ```

</details>

<details>

<summary>**Understanding Lecture Notes** </summary>

> **lecture_notes.pdf**
> <a href="https://s3.ap-south-1.amazonaws.com/new-assets.ccbp.in/frontend/loading-data/niat_static/niat_coding_questionsgenai-principles.pdf" target="_blank"> https://s3.ap-south-1.amazonaws.com/new-assets.ccbp.in/frontend/loading-data/niat_static/niat_coding_questionsgenai-principles.pdf </a>
> <br>

> **Prompt**

> ```
> Extract the topics from these notes? Are 'LLMs' topics covered in these notes?
> ```

</details>

<details>

<summary>**Understanding Medical Research Paper** </summary>

> **research_paper.pdf**
> <a href="https://s3.ap-south-1.amazonaws.com/new-assets.ccbp.in/frontend/loading-data/niat_static/niat_coding_questionscrispr_immunotherapy_discoveries.pdf" target="_blank"> https://s3.ap-south-1.amazonaws.com/new-assets.ccbp.in/frontend/loading-data/niat_static/niat_coding_questionscrispr_immunotherapy_discoveries.pdf </a>
> <br>

> **Prompt**

> ```
> Summarize the latest discoveries about this medical treatment
> ```

</details>

<details>

<summary>**Preparing Lesson Plans - Teachers** </summary>

> **curriculum_guide.pdf**
> <a href="https://s3.ap-south-1.amazonaws.com/new-assets.ccbp.in/frontend/loading-data/niat_static/niat_coding_questionsbtech_1st_sem_curriculum.pdf" target="_blank"> https://s3.ap-south-1.amazonaws.com/new-assets.ccbp.in/frontend/loading-data/niat_static/niat_coding_questionsbtech_1st_sem_curriculum.pdf </a>
> <br>

> **Prompt**

> ```
> Prepare lesson plans for the topics mentioned in this curriculum
> ```

</details>

## 6. Working with Presentations

Presentations contain structured information, but sometimes we need to quickly understand the main message or extract specific details

<details>

<summary>**Creating PPT ** </summary>

> **Prompt**

> ```
> Create a PPT on Generative AI
> ```

</details>

<details>

<summary>**Extracting Key Takeaways** </summary>

> **training_slides.ppt**
> <a href="https://s3.ap-south-1.amazonaws.com/new-assets.ccbp.in/frontend/loading-data/niat_static/niat_coding_questionsGenerative-AI-Reshaping-Our-World_wecompress.com_y9gwfx.pptx" target="_blank"> https://s3.ap-south-1.amazonaws.com/new-assets.ccbp.in/frontend/loading-data/niat_static/niat_coding_questionsGenerative-AI-Reshaping-Our-World_wecompress.com_y9gwfx.pptx </a>
> <br>

> **Prompt**

> ```
> Extract all the learning objectives and key takeaways from this training
> ```

</details>

<details>

<summary>**Updating PPT** </summary>

> **draft_slides.pptx**
> <a href="https://s3.ap-south-1.amazonaws.com/new-assets.ccbp.in/frontend/loading-data/niat_static/niat_coding_questionsGenerative-AI-Reshaping-Our-World_wecompress.com_y9gwfx.pptx" target="_blank"> https://s3.ap-south-1.amazonaws.com/new-assets.ccbp.in/frontend/loading-data/niat_static/niat_coding_questionsGenerative-AI-Reshaping-Our-World_wecompress.com_y9gwfx.pptx </a>
> <br>

> **Prompt**

> ```
> How can I make this presentation more engaging and professional?
> ```

> **lesson_slides.pptx**
> <a href="https://s3.ap-south-1.amazonaws.com/new-assets.ccbp.in/frontend/loading-data/niat_static/niat_coding_questionsGenerative-AI-Reshaping-Our-World_wecompress.com_y9gwfx.pptx" target="_blank"> https://s3.ap-south-1.amazonaws.com/new-assets.ccbp.in/frontend/loading-data/niat_static/niat_coding_questionsGenerative-AI-Reshaping-Our-World_wecompress.com_y9gwfx.pptx </a>
> <br>

> **Prompt**

> ```
> Convert this presentation into interactive activities for student engagement
> ```

</details>

<details>

<summary>**Analysing Presentations** </summary>

> **Instructions**
> Please take two PowerPoint presentations of your own and compare them
> <br>

> **Prompt**

> ```
> Compare these two presentations and tell me which one has stronger arguments
> ```

</details>
