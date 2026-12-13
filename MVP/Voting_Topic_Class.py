#!/usr/bin/env python3


class Vote(object):
    
    def __init__(self, topic, votes_for=0, votes_against=0):

        self.topic = topic
        self.votes_for = votes_for
        self.votes_against = votes_against
        self.total_votes = votes_for + votes_against

    def add_vote_for(self, new_votes):

        self.votes_for += new_votes
        self.total_votes += new_votes

    def add_vote_against(self, new_votes):
            
        self.votes_against += new_votes
        self.total_votes += new_votes

    def calc_ratio(self):
        
        perc_for = (self.votes_for / self.votes_against ) * 100
        perc_against = 100 - perc_for

        return(f"for {perc_for:.2f}%\nagainst {perc_against:.2f}")

    def __str__(self):

        return self.calc_ratio()

    def export(self, destination):
        destination = "Voting_Data/"+destination 
        try:

            with open(destination, "w") as f:
                
                f.write(f"Topic : {self.topic}\nVotes in Favour : {self.votes_for}\nVotes Against : {self.votes_against}\n")

            return f"{destination} file created and written to"

        except:

            return f"Writing Failed"

