import requests
from bs4 import BeautifulSoup
import time
import pandas as pd
headers = {
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36'
}

#creating an empty list to store the data later
all_data = []
url_list = [
   "https://www.imot.bg/obiavi/prodazhbi/grad-plovdiv/belomorski?raioni=6352~6353~",
   "https://www.imot.bg/obiavi/prodazhbi/grad-plovdiv/vastanicheski?raioni=5977~6354~",
   "https://www.imot.bg/obiavi/prodazhbi/grad-plovdiv/izgrev?raioni=5672~5673~5978~5979~5980~5987~6355~6356~6357~6358~6359~",
   "https://www.imot.bg/obiavi/prodazhbi/grad-plovdiv/industrialna-zona-yug?raioni=5981~5982~5983~",
   "https://www.imot.bg/obiavi/prodazhbi/grad-plovdiv/komatevo?raioni=5984~6360~6361~6362~6363~",
   "https://www.imot.bg/obiavi/prodazhbi/grad-plovdiv/karshiyaka",
   "https://www.imot.bg/obiavi/prodazhbi/grad-plovdiv/kyuchuk-parizh",
   "https://www.imot.bg/obiavi/prodazhbi/grad-plovdiv/marasha?raioni=5988~",
   "https://www.imot.bg/obiavi/prodazhbi/grad-plovdiv/ostromila",
   "https://www.imot.bg/obiavi/prodazhbi/grad-plovdiv/proslav?raioni=5991~5992~5993~5994~6365~6366~6367~6368~",
   "https://www.imot.bg/obiavi/prodazhbi/grad-plovdiv/trakiya",
   "https://www.imot.bg/obiavi/prodazhbi/grad-plovdiv/filipovo?raioni=5996~5998~6364~6369~6370~",
   "https://www.imot.bg/obiavi/prodazhbi/grad-plovdiv/hristo-smirnenski",
   "https://www.imot.bg/obiavi/prodazhbi/grad-plovdiv/tsentar"
]
i = 0
#Looping for every url in the list of regions
for base_url in url_list:

    base_scrape_page = requests.get(base_url)

    baseDoc = BeautifulSoup(base_scrape_page.text, "html.parser")

    #finding how many pages are there in the link some have 25 others 11 and so on.
    raw_pages = baseDoc.find("div", attrs={"class":"a saveSlink gray"}) 
    if not raw_pages.text.isdigit():
                continue
    pages = int(raw_pages.text) # converting to int so we can later use it in the next loop
    
    
    time.sleep(3)
    for page in range(1, pages + 1):

        #check if theres a ? sign in the url so we know where to put the p-{page} for pages
       if "?" in base_url:
        parts = base_url.split('?')
        main = parts[0]
        query = parts[1]
        url = f"{main}/p-{page}?{query}"
        
       else:
        url = f"{base_url}/p-{page}"
        
    # accessing the url by requests library
       page_to_scrape = requests.get(url)
      
        # the encoding used in this site is windows-1251 rather than utf-8 so we match that to get the data
       page_to_scrape.encoding = 'windows-1251'
        # parsing the html with bs4
       doc = BeautifulSoup(page_to_scrape.text, "html.parser")



       prices = doc.findAll("div", attrs={"class":"price"})
       roomsLoc = doc.findAll("a", attrs={"class":"title saveSlink"})
       infos  = doc.findAll("div", attrs={"class":"info"})

      




       for price, room, info in zip(prices, roomsLoc, infos):

            info_list = None
            if "кв.м" in info.text:
                info_list = info
            else:
               continue



            rooms_count = room.contents[0]
            raw_loc = room.find("location").contents[0].split(',')
            raw_price = price.find("div").contents[0]

            # Result: "109 999 €"
                # cleaning (removeing '€' and the intervals)
            clean_price = raw_price.replace('€', '').replace(' ', '').strip()

            #checking if the price is given value or only on ask

            if not clean_price.isdigit():
                continue

            final_price = int(clean_price) #converting to int so we could later use .mean() and math operations
            final_room = rooms_count.replace("Продава ", "")
            final_city = raw_loc[0].replace("град ", "")
            final_region = raw_loc[1].strip()

            #cleaning info/description text so we only get the square meters of the estate

            raw_area = info_list.text.split(',') # spliting the raw text so we only get the square area

            final_area = int(raw_area[0].strip().replace(" кв.м", "")) #Only the first part of the split and only nums to convert to int




            print(f"No {i}| final price {final_price} | Rooms: {final_room} | City: {final_city} | Region: {final_region} | Area: {final_area} ")

            data_row = {
                    'Price': final_price,
                    'Area': final_area, # Новата колона
                    'Type': final_room,
                    'City': final_city,
                    'Region': final_region
                }
            all_data.append(data_row)
            i  += 1
            

       time.sleep(3)
df = pd.DataFrame(all_data)


print("Check:")
print(df.head())



df.to_csv('imoti_plovdiv.csv', index=False, encoding='utf-8-sig')

print(f"Ready {len(df)} имота.")