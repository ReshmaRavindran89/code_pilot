from django.shortcuts import render,get_object_or_404
from answer.models import  Answer
from rest_framework.generics import CreateAPIView,ListAPIView,UpdateAPIView
from answer.models import Answer
from answer.serializers import AnswerSerializer
from rest_framework import authentication,permissions
# from assessments.permissions import AdminOnly
from submission.models import Submission
from answer.permissions import StudentOnly
from questions.serializers import QuestionSerializer
from questions.models import Question
# Create your views here.


class AnswerCreateView(CreateAPIView):
    authentication_classes=[authentication.TokenAuthentication]
    permission_classes=[StudentOnly]
    serializer_class=AnswerSerializer
    queryset=Submission.objects.all()

    def perform_create(self, serializer):
        submission_id = self.kwargs.get('pk')
        submission = get_object_or_404(

                        Submission,id=submission_id)

        # answer = Answer.objects.create(
        #      submission=submission,
        #                  # other required fields
        #                  )
        # serializer.save(submission_id=submission_id)

        question = serializer.validated_data['question']

        # Check whether question belongs to this assessment
        if question.assessment_id != submission.assessment_id:
            raise serializer.ValidationError(
                {"question": "This question does not belong to this assessment."}
            )

        serializer.save(submission=submission)


    


class AnswerListView(ListAPIView):
    authentication_classes=[authentication.TokenAuthentication]
    permission_classes=[StudentOnly]
    queryset=Question.objects.all()
    serializer_class=QuestionSerializer


class AnswerUpdateView(UpdateAPIView):
    authentication_classes=[authentication.TokenAuthentication]
    permission_classes=[StudentOnly]
    
    serializer_class=AnswerSerializer

    queryset=Answer.objects.all()

    
    # def perform_create(self, serializer):
    #     submission_id = self.kwargs.get('pk')
    #     submission = get_object_or_404(

    #                     Submission,id=submission_id)

    #     answer = Answer.objects.create(
    #          submission=submission,
    #                      # other required fields
    #                      )
    #     serializer.save(submission_id=submission_id)

    

    # def get_object(self):
    #     return Answer.objects.get()