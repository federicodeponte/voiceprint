"""Assign roster labels to diarized groups using solo audio evidence."""
import numpy as np

def name_groups(vectors, groups, activity, matrix, roster, merge_floor, score_floor, min_solo):
    """Return named solo frame masks at 10 ms resolution."""
    solo = activity.sum(axis=0) == 1
    scores = vectors @ vectors.T
    active = activity[groups]
    shares_time = (active.astype(np.int32) @ active.T.astype(np.int32)) > 10
    clusters = [{int(i)} for i in range(len(groups))]
    if merge_floor < 1:
        while True:
            merges = [(float(scores[np.ix_(list(a),list(b))].min()), i,j)
                      for i,a in enumerate(clusters) for j,b in enumerate(clusters)
                      if i<j and not shares_time[np.ix_(list(a),list(b))].any()]
            best, i,j = max(merges, default=(-1,0,0))
            if best<merge_floor:
                break
            clusters[i] |= clusters.pop(j)
    spans=[]
    for group in clusters:
        idx = sorted(group)
        time = active[idx].any(axis=0) & solo
        if time.sum() < min_solo * 100:
            continue
        weights = (active[idx] & solo).sum(axis=1)
        v = np.average(vectors[idx],axis=0,weights=weights)
        match=matrix @ (v/np.linalg.norm(v))
        first,second=np.argsort(match)[-1:-3:-1]
        if match[first]>=score_floor and match[first]-match[second]>=.05:
            spans.append((str(roster[first]), time))
    return spans
