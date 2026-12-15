from collections import deque 


class Solution:
    def ladderLength(self, beginWord: str, endWord: str, wordList: List[str]) -> int:
        graph = {}

        for word in wordList:
            for i in range(len(beginWord)):
                construction = word[: i] + "#" + word[i + 1:]

                if construction in graph:
                    graph[construction].append(word)
                else:
                    graph[construction] = [word]
        
        visited = set()
        queue = deque()
        queue.append(beginWord)

        counter = 1
        while queue:
            print(f"counter={counter}  queue={queue}  visited={visited}")
            for _ in range(len(queue)):
                word = queue.popleft()

                if word == endWord:
                    return counter
                
                for i in range(len(beginWord)):
                    const = word[:i] + '#' + word[i+1:]

                    if const not in visited:
                        visited.add(const)
                        if const in graph:
                            queue.extend(graph[const])
            counter += 1
        return 0



