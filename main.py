from bs4 import BeautifulSoup
import requests
import time

input= input('Put some space-separated skills that u are not familiar with: ')
unfamiliar_skills = input.split()
print(f'Filtreing out {unfamiliar_skills}')

def find_jobs():
    html_text = requests.get('https://www.timesjobs.com/candidate/job-search.html?searchType=personalizedSearch&from=submit&txtKeywords=python&txtLocation=').text
    soup = BeautifulSoup(html_text, 'lxml')
    jobs = soup.find_all('li', class_= "clearfix job-bx wht-shd-bx")
    for index, job in enumerate(jobs):
        i = 0
        published_date = job.find('span', class_= "sim-posted").span.text
        skills = job.find('span', class_="srp-skills").text.replace(',', '+')
        cp_name = job.find('h3', class_="joblist-comp-name").text
        link = job.header.h2.a['href']

        for skill in unfamiliar_skills:
            if skill in skills.lower():
             i += 1

        if i == 0:
            with open(f'posts/{index}.txt', 'w') as f:
                f.write(f"Company Name:' {cp_name.strip()} \n")
                f.write(f"Skills: {skills.strip()} \n")
                f.write(f"Link: {link} \n")

            print(f'File {index} saved')




if __name__ == '__main__':
    while True:
        find_jobs()
        time_wait = 1
        print(f'Waiting {time_wait} minutes ...')
        time.sleep(time_wait * 60)
