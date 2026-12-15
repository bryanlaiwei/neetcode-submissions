class Twitter:

    def __init__(self):
        self.posts = {}
        self.followers = {}
        self.time = 0

    def postTweet(self, userId: int, tweetId: int) -> None:
        if userId not in self.posts:
            self.posts[userId] = deque(maxlen = 10)

        self.posts[userId].append((self.time, tweetId))
        self.time += 1

    def getNewsFeed(self, userId: int) -> List[int]:
        lst, res = [], []

        for followee in self.followers.get(userId, set()) | {userId}:
            if followee in self.posts:
                time, tweetId = self.posts[followee][-1]
                lst.append((time, tweetId, followee, -1))
        
        h = heapq.nlargest(10, lst)

        while h and len(res) < 10: 
            _, tweetId, user, idx = heapq.heappop_max(h)
            idx -= 1
            res.append(tweetId)

            if self.posts[user] and abs(idx) <= len(self.posts[user]):
                time, tweetId = self.posts[user][idx]
                heapq.heappush_max(h, (time, tweetId, user, idx))
        
        return res

    def follow(self, followerId: int, followeeId: int) -> None:
        if followerId not in self.followers:
            self.followers[followerId] = set()
        
        self.followers[followerId].add(followeeId)

    def unfollow(self, followerId: int, followeeId: int) -> None:
        if followerId in self.followers:
            self.followers[followerId].discard(followeeId)
        
# design:
# we have one dict for user : posts, where post should be in deque of max len 10
# note that we should store (time, tweetId) in the above deque
# we have another dict for user : following, where followers should be in set

# when getting news feed, we do this:
# 1. gather the latest post of all followers and the user himself, put into a list
#    with the structure of (time, tweetId, userId, idx)
# 2. we create a max heap using nlargest, where nlargest is 10
# 3. pop, then insert the next latest post of that person, if available
# 4. keep going until we have the res list filled