

#this class calculates per retrieved doc , so it acts on a single list of bools
class Ranking:
    
    @staticmethod
    def hit_at_k(relevance: list[bool], k: int) -> int:
        for i in range(min(len(relevance), k)):
            if relevance[i]:
                return 1
        return 0
    
    @staticmethod
    def reciprocal_rank_at_k (relevance: list[bool], k: int) -> float :
        for i in range( min( len(relevance) , k)):
            if relevance[i]:
                return 1 / (i+1)
        return 0.0    
    
    @staticmethod
    def precision_at_k(relevance: list[bool], k: int) -> float :
        total = 0
        for i in range( min( len(relevance) , k)):
            if relevance[i]:
                total+=1
        return total / k
    
    @staticmethod
    def recall_at_k( matched_pages: list[set[tuple[str, int]]], ground_truth_pages: set[tuple[str, int]], k: int) -> float:
        result = set()
        for i in range( min( len(matched_pages) , k ) ):
            result.update(matched_pages[i])
        return len(result) / len(ground_truth_pages) if len(ground_truth_pages) > 0 else 0.0
    