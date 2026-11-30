curl -X POST -s -i "http://127.0.0.1:5000/submit" -H "Content-Type: application/json" -d '{"text":"I spent three hours yesterday trying to figure out why our monthly customer survey numbers weren'\''t matching the spreadsheet from last week. It turns out the form was accidentally counting people who clicked '\''submit'\'' twice because the page took too long to load. Furthermore, addressing this pivotal challenge requires a multifaceted approach that fosters seamless communication across all team members. By leveraging robust organizational strategies and holistic improvements, our group can unlock unprecedented clarity and elevate our overall productivity to new heights."}'
HTTP/1.1 200 OK
Server: Werkzeug/3.1.9 Python/3.12.13
Date: Mon, 30 Nov 2026 06:05:19 GMT
Content-Type: application/json
Content-Length: 341
Connection: close

{
  "combined_score": 0.4685364321596969,
  "confidence": 0.4383,
  "content_id": "c_f24fc8e9b21b",
  "creator_id": "eval_appeal_1",
  "guess": "",
  "label": [
    "unsure",
    "We think that it is unclear whether this text is written by AI or a person."
  ],
  "model_score": 0.4383,
  "style_score": 0.4987728643193938,
  "text_length": 572
}



curl -X POST -s -i "http://127.0.0.1:5000/submit" -H "Content-Type: application/json" -d '{"text":"In today'\''s rapidly changing workplace, maintaining clear communication and reliable scheduling remains a cornerstone of long-term team success and mutual trust. To fix the confusion with the break room schedule, I printed out a new sheet and taped it next to the fridge so people stop double-booking the afternoon shift. I also moved the cleaning supplies under the sink since they were blocking the back door.", "creator_id":"eval_appeal_2"}'
HTTP/1.1 200 OK
Server: Werkzeug/3.1.9 Python/3.12.13
Date: Mon, 30 Nov 2026 06:07:20 GMT
Content-Type: application/json
Content-Length: 347
Connection: close

{
  "combined_score": 0.43093742943623947,
  "confidence": 0.4098,
  "content_id": "c_9e8432843dc8",
  "creator_id": "eval_appeal_2",
  "guess": "",
  "label": [
    "unsure",
    "We think that it is unclear whether this text is written by AI or a person."
  ],
  "model_score": 0.4098,
  "style_score": 0.452074858872479,
  "text_length": 410
}







curl -X POST -s -i "http://127.0.0.1:5000/submit" -H "Content-Type: application/json" -d '{"text":"The utilization of daily reading habits facilitates the expansion of vocabulary and comprehension skills within young learners. Specifically, the implementation of consistent evening study routines serves to mitigate academic struggles, thereby creating a more resilient and capable student body prepared to navigate future educational challenges.", "creator_id":"eval_appeal_3"}'
HTTP/1.1 200 OK
Server: Werkzeug/3.1.9 Python/3.12.13
Date: Mon, 30 Nov 2026 06:09:34 GMT
Content-Type: application/json
Content-Length: 348
Connection: close

{
  "combined_score": 0.3351757589370239,
  "confidence": 0.2829,
  "content_id": "c_c2e1a04a2a25",
  "creator_id": "eval_appeal_3",
  "guess": "",
  "label": [
    "unsure",
    "We think that it is unclear whether this text is written by AI or a person."
  ],
  "model_score": 0.2829,
  "style_score": 0.38745151787404775,
  "text_length": 347
}




curl -X POST -s -i "http://127.0.0.1:5000/submit" -H "Content-Type: application/json" -d '{"text":"Here are the notes from yesterday'\''s neighborhood committee meeting: Park Cleanup: Delving into the community feedback revealed a pivotal opportunity to organize a weekend trash pickup, resulting in a transformative improvement to the overall appearance of our shared green spaces. Parking Signs: By meticulously reviewing the street layout, we have fostered a more intuitive and seamless parking experience that empowers residents to find spots effortlessly. Budget Update: We resolved a crucial discrepancy within the supply fund, ensuring transparent financial tracking and reinforcing our commitment to uncompromising accountability.", "creator_id":"eval_appeal_4"}' 
HTTP/1.1 200 OK
Server: Werkzeug/3.1.9 Python/3.12.13
Date: Mon, 30 Nov 2026 06:11:00 GMT
Content-Type: application/json
Content-Length: 348
Connection: close

{
  "combined_score": 0.3590131215872483,
  "confidence": 0.2481,
  "content_id": "c_9dc2636d158e",
  "creator_id": "eval_appeal_4",
  "guess": "",
  "label": [
    "unsure",
    "We think that it is unclear whether this text is written by AI or a person."
  ],
  "model_score": 0.2481,
  "style_score": 0.46992624317449655,
  "text_length": 636
}




curl -X POST -s -i "http://127.0.0.1:5000/submit" -H "Content-Type: application/json" -d '{"text":"Dear Hiring Manager, I am writing to express my profound enthusiasm for the Customer Support position at your esteemed company. Throughout my previous roles, I have cultivated a comprehensive foundation in problem-solving, meticulously honing my ability to assist clients and collaborate effectively within fast-paced teams. I am eager to leverage my communication skills to drive meaningful results and contribute to your continued success.", "creator_id":"eval_appeal_5"}'
HTTP/1.1 200 OK
Server: Werkzeug/3.1.9 Python/3.12.13
Date: Mon, 30 Nov 2026 06:12:47 GMT
Content-Type: application/json
Content-Length: 348
Connection: close

{
  "combined_score": 0.5346221286098454,
  "confidence": 0.6049,
  "content_id": "c_5fff7031c2c2",
  "creator_id": "eval_appeal_5",
  "guess": "",
  "label": [
    "unsure",
    "We think that it is unclear whether this text is written by AI or a person."
  ],
  "model_score": 0.6049,
  "style_score": 0.46434425721969064,
  "text_length": 441
}