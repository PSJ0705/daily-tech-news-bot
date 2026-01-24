import requests
# 뉴스 목록(URL) 가져오는 역할

def get_top_stories():
    #뉴스 리스트 가져오기
    try:
        url = 'https://hacker-news.firebaseio.com/v0/topstories.json?print=pretty'
        response = requests.get(url)
        top_stories = response.json()

        print("---뉴스 수집 시작---")
        news_list = []

        for story_id in top_stories[:5]:
            #상세주소 만들기
            story_url = f"https://hacker-news.firebaseio.com/v0/item/{story_id}.json"

            #요청 보내기
            response = requests.get(story_url)

            #데이터화 시키기
            story_data = response.json()

            #제목과 URL만 뽑아서 프린트
            print(f"제목 : {story_data['title']}")
            print(f"URL : {story_data['url']}")
            news = {'title': story_data['title'],'url': story_data['url']}
            news_list.append(news)
        return news_list


    except Exception as e:
        return f"실패 : {e}"


if __name__ == "__main__":
    test = get_top_stories()
    print(test)






