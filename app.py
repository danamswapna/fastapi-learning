from fastapi import FastAPI
from fastapi.responses import JSONResponse
from pydantic import BaseModel,Feild,computed_field
from typing import Literal,Annotated
import pickle
import pandas as pd

#import the ml model
with ope('model.pkl','rb') as f:
  model=pickel.loaf(f)

  app=FastAPI()

  tier_1_cities=["mumbai","delhi","bangalore","chennai","kolkata","hyderabad","pune"]
  tier_2_cities=["jaipur","chandigarh","indore","lucknow","patna","ranchi","visakhapatnam","coimbatore","bhopal","nagpure","vadodara","surat","rajkot","jodhpur","raipur","amirtsar","varanasi","agra","dehradun","mysore","jabalpur","guwahati","thiruvananthapuram","ludhiana","nashik","allahabad","udaipur","aurangabad","hubli","belgaum","salem","vijayawada","tiruchirappalli","bhavnagar","gwalior","bhanbad","bareilly","aligarh","gaya","kozhikode","warangal","kolhapur","bilaspur","jalandhar","noida","guntur","asansol","siliguri"]

  #pydantic model to validate incoming data
  class UserInput(BaseModel):
    age:Annotated[int, Feild(...,gt=0, lt=120, description='age of the user')]
    weight:Annotated[float, Feild(...,gt=0, description='weight of the user')]
    height:Annotated[float, Feild(...,gt=0, lt=2.5, description='height of the user')]
    incoming_lpa:Annotated[float, Feild(...,gt=0, description='annual salary of the user in lpa')]
    smoker:Annotated[boll, Feild(..., description='is user a smoker')]
    city:Annotated[str, Feild(..., description='the city that the user belongs to')]
    occupation:Annotated[Literal['retired','freelancer','student','government_job',business_owner,'unemployed','private_job'], Feild(...,description='occupation of the user')]

    @computed_field
    @property
    def bmi(self) -> folat:
      returnself.weight/(self.height**2)

      @computed_field
      @property
      def lifestyle_risk(self) -> str:
          if self.smoker["smoker"] and self.bmi["bmi"]>30:
            return "high"
          elif self.smoker or self.bmi >27:
            return "medium"
          else:
            return "low"

      @computed_field
      @property
      def age_group(self) ->str:
        if self.age <25:
          return "young"
        elif self.age <45:
          return "adult"
        elif self.age <60:
          return "middle_aged"
        return "senior"

      @computed_field
      @property
      def city_tier(self) -> int:
          if self.city in tier_1_cities:
            return 1
          elif self.city in tier_2_cities:
            return 2
          else:
            return 3
@app.post('/predict')
def predict_premium(data:userInput):

  input_df=pd.DataFrame([{
    'bmi':data.bmi,
    'age_group':data.age_group,
    'lifestyle_risk':data.lifestyle_risk,
    'city_tier':data.city_tier,
    'income_lpa':data.income_lpa,
    'occupation':data.occupation

  }])
  prediction=model.predict(input_df)[0]

  return JSONResponse(status_code=200,content={'predicted_category':prediction})
