#Function: This program determines if a student will be admitted or rejected.
#Input:  Interactive
#Output: Accept or Reject

# Get input and convert to correct data type for testScore and classRank
testScoreString=60
classRankString=87

# Test using admission requirements and print Accept or RejectTest
def evaluate_application(testScore, classRank):
   if testScore >= 60:
      if classRank >= 87:
         return "Accept"
      else:
         return "Reject"
   elif testScore >= 87:
         if classRank >= 60:
            return "Accept"
         else:
            return "Reject"
   elif testScore >= 70:
         if classRank >= 75:
            return "Accept"
         else:
            return "Reject"
   else:
      return "Reject"