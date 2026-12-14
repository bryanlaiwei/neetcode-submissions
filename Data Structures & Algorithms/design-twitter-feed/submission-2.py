class Twitter:

    def __init__(self):
        self.time = 0
        self.following = {} # user: set(ppl that this user follows)
        self.posts = {} # user: [(tweetId, time)]

    def postTweet(self, userId: int, tweetId: int) -> None:
        if userId not in self.posts:
            self.posts[userId] = []
        
        self.posts[userId].append((tweetId, self.time))
        self.time += 1

    def getNewsFeed(self, userId: int) -> List[int]:
        res, h = [], []

        if userId in self.following:
            for user in self.following[userId]:
                if user in self.posts and self.posts[user]:
                    time, tweetId = self.posts[user][-1][1], self.posts[user][-1][0]
                    heapq.heappush_max(h, (time, tweetId, user, -1))
        
        if userId in self.posts and self.posts[userId]:
            time, tweetId = self.posts[userId][-1][1], self.posts[userId][-1][0]
            heapq.heappush_max(h, (time, tweetId, userId, -1))
        
        while len(res) < 10 and h:
            res.append(h[0][1])
            user, idx = h[0][2], h[0][3] - 1
            heapq.heappop_max(h)
            if user in self.posts and len(self.posts[user]) >= abs(idx):
                time, tweetId = self.posts[user][idx][1], self.posts[user][idx][0]
                heapq.heappush_max(h, (time, tweetId, user, idx))
        
        return res


    def follow(self, followerId: int, followeeId: int) -> None:
        if followerId not in self.following:
            self.following[followerId] = set()
        
        if followeeId != followerId:
            self.following[followerId].add(followeeId)

    def unfollow(self, followerId: int, followeeId: int) -> None:
        if followerId in self.following: 
            self.following[followerId].discard(followeeId)
