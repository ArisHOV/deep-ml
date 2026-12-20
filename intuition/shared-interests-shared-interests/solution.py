def overlap(likes_a, likes_b):
    # likes_a, likes_b: what each person is into, e.g. ["chess", "jazz"]
    # return how much their interests overlap: 0 = nothing, 1 = identical
    likes_a = set(likes_a)
    likes_b = set(likes_b)
    share_interest_count = likes_a.intersection(likes_b)
    denom = len(likes_a.union(likes_b))
    return len(share_interest_count) / denom

