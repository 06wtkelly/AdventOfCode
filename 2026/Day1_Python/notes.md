# Notes From This Challenge

It's been over a year since my DSA course, so it was fun getting back into
the mindset of what was available and finding clever solutions.

This day was a nice breezy start. Though I will admit the solution took me a bit.

I did well on knowing that I could use a hash map (Dict in Python) to create a
frequency table of the IDs from the input list.

## Part 1
Originally, I tried building a fixed-sized heap (size=3) that is created and updated
alongside the frequency table. The idea was that since the heap was "auto" sorted,
min-heap keeping the smallest value at index 0, that as soon as a larger
frequency than that in index 0 could just be replaced. That way after a single pass
of the data, the top 3 most common ids were available in the heap. And this had worked
for part 1 (although accidentally i think - flaws in the logic).

## Part 2
For part 2, I could not get it working. This lead to me doing a little scrolling
through the reddit page and was watching some of the visualisation using sorting!
It was such a simple answer that still gave super linear time (dependent on using
the correct sorting algorithms ofcourse). It made me rethink how I approached this
event. 

## Thoughts
I was super keen on finding the clever use a heap, when there was a simple
approach available, and it's definitely shown me that I need to take a step
back first and explore all my options and not just use my first idea.

## Future Improvement
Soon I'm going to try porting this over to Rust and start using it for
all the days, as I really do want to learn the language. AND this event
and the reddit has given me cool weekend projects on making 
visualisations for each of the problems.
