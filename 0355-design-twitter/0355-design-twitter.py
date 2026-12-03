class Twitter:
    def __init__(self):
        self.time = 0
        self.tweets = {}
        self.follows = {}

    def postTweet(self, userId: int, tweetId: int) -> None:
        self.time += 1
        self.tweets.setdefault(userId, []).append((self.time, tweetId))

    def getNewsFeed(self, userId: int) -> list[int]:
        people = self.follows.get(userId, set()) | {userId}
        all_tweets = []

        for person in people:
            all_tweets.extend(self.tweets.get(person, []))

        all_tweets.sort(reverse=True)
        return [tweet_id for _, tweet_id in all_tweets[:10]]

    def follow(self, followerId: int, followeeId: int) -> None:
        self.follows.setdefault(followerId, set()).add(followeeId)

    def unfollow(self, followerId: int, followeeId: int) -> None:
        self.follows.get(followerId, set()).discard(followeeId)