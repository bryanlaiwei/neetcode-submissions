class Twitter:

    def __init__(self):
        self.time = 0
        self.following = {} # user: set(ppl that this user follows)
        self.posts = {} # user: deque((time, tweetId))

    def postTweet(self, userId: int, tweetId: int) -> None:
        if userId not in self.posts:
            self.posts[userId] = deque(maxlen = 10)
        
        self.posts[userId].append((self.time, tweetId))
        self.time += 1

    def getNewsFeed(self, userId: int) -> List[int]:
        res, lst = [], []

        # go through all following people to get the heap of latest posts
        for user in self.following.get(userId, set()) | {userId}:
            if user in self.posts:
                time, tweetId = self.posts[user][-1]
                lst.append((time, tweetId, user, -1))
        
        h = heapq.nlargest(10, lst)
        
        # 10 latest posts selection for feed
        while len(res) < 10 and h:
            res.append(h[0][1])
            user, idx = h[0][2], h[0][3] - 1
            heapq.heappop_max(h)
            if len(self.posts[user]) >= abs(idx):
                time, tweetId = self.posts[user][idx]
                heapq.heappush_max(h, (time, tweetId, user, idx))
        
        return res


    def follow(self, followerId: int, followeeId: int) -> None:
        if followerId not in self.following:
            self.following[followerId] = set()
        
        self.following[followerId].add(followeeId)

    def unfollow(self, followerId: int, followeeId: int) -> None:
        if followerId in self.following: 
            self.following[followerId].discard(followeeId)
