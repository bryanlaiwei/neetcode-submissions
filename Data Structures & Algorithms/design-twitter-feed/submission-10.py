class Twitter:

    def __init__(self):
        self.time = 0
        self.posts = {} 
        self.following = {}
        # posts: userId: deque(maxlen = 10) of (time, tweetId)
        # following: userId: set() of userId

    def postTweet(self, userId: int, tweetId: int) -> None:
        if userId not in self.posts: 
            self.posts[userId] = deque(maxlen = 10)
        self.time += 1

        self.posts[userId].append((self.time, tweetId))

    def getNewsFeed(self, userId: int) -> List[int]:
        lst, res = [], []

        for followee in self.following.get(userId, set()) | {userId}:
            if followee in self.posts:
                time, tweetId = self.posts[followee][-1]
                lst.append((time, tweetId, followee, -1))
        
        h = heapq.nlargest(10, lst)

        while h and len(res) < 10:
            _, tweetId, userId, index = heapq.heappop_max(h)
            res.append(tweetId)
            index -= 1
            if abs(index) <= len(self.posts[userId]):
                time, tweetId = self.posts[userId][index]
                heapq.heappush_max(h, (time, tweetId, userId, index))
        
        return res

    def follow(self, followerId: int, followeeId: int) -> None:
        if followerId not in self.following:
            self.following[followerId] = set()
        
        self.following[followerId].add(followeeId)

    def unfollow(self, followerId: int, followeeId: int) -> None:
        if followerId in self.following:
            self.following[followerId].discard(followeeId)
        
