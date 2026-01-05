my_json = {
  "title": "Electricity",
  "logoPosition": "right",
  "pages": [
   {
    "name": "page1",
    "elements": [
     {
      "type": "text",
      "name": "fossil",
      "title": "Percentage of fossil sources in total  energy consumption?"
     },
     {
      "type": "text",
      "name": "Ac",
      "title": "Total energy consumption from fossil sources",
      "isRequired": True
     },
     {
      "type": "boolean",
      "name": "question1",
      "title": "Does the company use fossil fuels?"
     },
     {
      "type": "radiogroup",
      "name": "question3",
      "title": "Total Number of employees in your company?",
      "choices": [
       "Less than 200",
       "Between 200 and 1000",
       "More than 1000"
      ]
     },
     {
      "type": "text",
      "name": "question4",
      "title": "Number of female employees"
     }
    ],
    "title": "Electricity Assessment"
   }
  ]
}