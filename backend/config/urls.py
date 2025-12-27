"""
URL configuration for config project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.1/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.conf.urls.static import static
from django.contrib import admin
from django.urls import path, include
from drf_spectacular.views import SpectacularAPIView, SpectacularRedocView, SpectacularSwaggerView

from app.api.account.account import *
from app.api.account.autentification import *
from rest_framework_simplejwt.views import TokenRefreshView

from app.api.account.teacher_account import *
from app.view import main_page
from config import settings

urlpatterns = ([
    path("admin/", admin.site.urls),
    path('static/main/', main_page, name='main'),
    path("api/",include([
        path("schema/",include([
            path('', SpectacularAPIView.as_view(), name='schema'),
            path('swagger-ui/', SpectacularSwaggerView.as_view(url_name='schema'), name='swagger-ui'),
            path('redoc/', SpectacularRedocView.as_view(url_name='schema'), name='redoc'),
        ])),
        path("all/", include([
            path("get/", include([
                path("lessons/learning-objective/", GetLessonsLearningObjective.as_view(), name="get-lessons_learning_objective"),
            ])),
        ])),
        path("clients/", include([
            path("authentification/", include([
                path("signup/", SignUpViewClients.as_view(), name="client_signup"),
                path("signin/", SignInViewClients.as_view(), name="client_signin"),
                path("email-confirmation/", ConfirmationEmailCode.as_view(), name="email_confirmation"),
                path("password-recovery/confirm/", ConfirmationPasswordRecoveryCode.as_view(), name="password_recovery_confirm"),
                path("password-recovery/", PasswordRecovery.as_view(), name="password_recovery"),
                path("email-confirmation/send/", SendingEmailConfirmationCode.as_view(), name="send_email_confirmation"),
                path("password-recovery/send/", SendingPasswordRecoveryConfirmationCode.as_view(), name="send_password_recovery_code"),
                path('token/refresh/', TokenRefreshView.as_view(), name='token_refresh'),
                path("update/all-parameters/", ClientUpdateAllParameters.as_view(), name="client_update_all_parameters"),
            ])),
            path("account/", include([
                path("link/", include([
                    path("study-contract/", LinkStudyContractClient.as_view(), name="link_study-contract_client"),
                    path("calendar-client/", LinkCalendarClient.as_view(),
                         name="link_calendar_client"),
                    path("delete-calendar/", DeleteLinkCalendarClient.as_view(),
                         name="delete_link_calendar_client"),
                ])),
                path("calendar/", include([
                    path("get-schedule/", GetSchedule.as_view(), name="get_schedule"),
                ])),
                path("get/", include([
                    path("count-bookings/", GetCountBookings.as_view(), name="get_count_bookings"),
                    path("personal-info/", GetPersonalInfo.as_view(), name='get_personal_info'),
                ])),
                path("avatar/", include([
                    path("loading/", AvatarLoadingClient.as_view(), name="avatar_loading_client"),
                    path("get-url/", GetAvatarUrlClient.as_view(), name="get_avatar_url_client"),
                ])),
            ])),
        ])),
        path("teachers/", include([
            path("authentification/", include([
                path("signup/", SignUpViewTeacher.as_view(), name="teacher_signup"),
                path("signin/", SignInViewTeacher.as_view(), name="teacher_signin"),
            ])),
            path("account/", include([
                path("avatar/", include([
                    path("loading/", AvatarLoadingTeacher.as_view(), name="avatar_loading_teacher"),
                    path("get-url/", GetAvatarUrlTeacher.as_view(), name="get_avatar_url_teacher"),
                    ])),
                path("name/first-last/", GetFLNameTeacher.as_view(), name="get_first_last"),
                path("link/study-contract/", LinkStudyContractTeacher.as_view(), name="link_study-contract_teacher"),
                path("calendar/", include([
                    path("creat-data/", CreatDataCalendar.as_view(), name="creat_calendar"),
                    path("schedule-future/", GetScheduleFutureTeacher.as_view(), name="get_schedule_future"),
                    path("delete-calendar/", DeleteCalendar.as_view(), name="delete_calendar"),
                ])),
                path("lesson_evaluation/", LessonEvaluation.as_view(), name="lesson_evaluation"),
            ])),
            path("teacher-best/", GetTeacherBest.as_view(), name="teacher_best"),
            path("get-invoice/",GetInvoice.as_view(), name="get_invoice")
        ])),
        path("admin/", include([
            path("all/", include([
                    path("application/", GetAllStudyContract.as_view(), name="get_all_application"),
                    path("schedule-teacher/", GetAllScheduleTeacher.as_view(), name="get_schedule_teacher"),
                ])),
            path("link/client-teacher/", LinkClientTeacher.as_view(), name="link_client_teacher"),
        ])),
    ])),
])
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
    urlpatterns += static(settings.STATIC_URL, document_root=settings.STATICFILES_DIRS[0])