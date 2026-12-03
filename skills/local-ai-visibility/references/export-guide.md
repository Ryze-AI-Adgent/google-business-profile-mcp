# Local AI visibility: what to collect and where

## 1. robots.txt

Open `https://` + your domain + `/robots.txt` in a browser and copy all of it. Sample: `examples/data/site/robots.txt`.

## 2. Page source

On the home page and the contact or location page: right-click › View page source, copy everything (or Save page as › "Web page, HTML only"). This shows what is there before any script runs. Send the `llms.txt` file or say whether the address returned a file. Samples: `examples/data/site/`.

## 3. Facts per source

For each location, note name, address, phone and hours (at least the days that differ) as shown on: your website, Google Business Profile, Bing Places, Apple Maps, Yelp, and the directories of your trade. Add the correct values. Screenshots or a typed table; sample: `examples/data/sample-listings-nap.csv`.

## 4. The assistant test

- Ask 3 to 5 customer questions in ChatGPT, Gemini, Perplexity and Copilot, signed out, each in a new chat.
- Mix questions that look for a business ("who repairs furniture in Springfield IL?") with questions about yours ("is Oak Street Furniture Repair open on Saturday?").
- Record date, time, place, assistant, question word for word, businesses named in order, sources shown, and any fact stated about you.
- Sample record: `examples/data/sample-assistant-answers.md`.
