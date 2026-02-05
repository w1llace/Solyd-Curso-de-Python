from twitter import Twitter
import time

consumer_key = ''
consumer_secret = ''

token_key = ''
token_secret = ''

twitter = Twitter(consumer_key,consumer_secret,token_key,token_secret)

'''
for i in range(1,100):
    twitter.tweet('Vamos testar nossa lib' +str(i))
    time.sleep(1)
'''

resp = twitter.tweet('Vamos testar nossa lib')

print(resp)