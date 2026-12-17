# coding: utf-8

from huaweicloudsdkcore.utils.http_utils import sanitize_for_serialization


class NotificationConfig:

    """
    Attributes:
      openapi_types (dict): The key is attribute name
                            and the value is attribute type.
      attribute_map (dict): The key is attribute name
                            and the value is json key in definition.
    """
    sensitive_list = []

    openapi_types = {
        'notification_action_types': 'list[str]',
        'validate_start_time': 'str',
        'validate_end_time': 'str',
        'effective_timezone': 'str',
        'notification_actions': 'list[NotificationAction]',
        'notification_template_info': 'NotificationTemplateInfo'
    }

    attribute_map = {
        'notification_action_types': 'notification_action_types',
        'validate_start_time': 'validate_start_time',
        'validate_end_time': 'validate_end_time',
        'effective_timezone': 'effective_timezone',
        'notification_actions': 'notification_actions',
        'notification_template_info': 'notification_template_info'
    }

    def __init__(self, notification_action_types=None, validate_start_time=None, validate_end_time=None, effective_timezone=None, notification_actions=None, notification_template_info=None):
        r"""NotificationConfig

        The model defined in huaweicloud sdk

        :param notification_action_types: **参数解释**： 通知支持的动作类型配置（alarm：触发，ok：恢复）。 **约束限制**： 列表元素取值只能是alarm和ok。 **取值范围**： 列表长度为1到2。 **默认取值**： 不涉及。 
        :type notification_action_types: list[str]
        :param validate_start_time: **参数解释**： 通知生效开始时间。 **约束限制**： 必须为时间值格式（00:00-23:59）。 **取值范围**： 时间范围为00:00到23:59。 **默认取值**： 不涉及。 
        :type validate_start_time: str
        :param validate_end_time: **参数解释**： 通知生效截止时间。 **约束限制**： 必须为时间值格式（00:00-23:59）。 **取值范围**： 时间范围为00:00到23:59。 **默认取值**： 不涉及。 
        :type validate_end_time: str
        :param effective_timezone: **参数解释**： 生效时间时区定义。 **约束限制**： 必须为时区格式。 **取值范围**： 不涉及。 **默认取值**： 不涉及。 
        :type effective_timezone: str
        :param notification_actions: **参数解释**： 通知终端列表。 **约束限制**： 不涉及。 **取值范围**： 列表对象数量为1到20。 **默认取值**： 不涉及。 
        :type notification_actions: list[:class:`huaweicloudsdkces.v2.NotificationAction`]
        :param notification_template_info: 
        :type notification_template_info: :class:`huaweicloudsdkces.v2.NotificationTemplateInfo`
        """
        
        

        self._notification_action_types = None
        self._validate_start_time = None
        self._validate_end_time = None
        self._effective_timezone = None
        self._notification_actions = None
        self._notification_template_info = None
        self.discriminator = None

        if notification_action_types is not None:
            self.notification_action_types = notification_action_types
        if validate_start_time is not None:
            self.validate_start_time = validate_start_time
        if validate_end_time is not None:
            self.validate_end_time = validate_end_time
        if effective_timezone is not None:
            self.effective_timezone = effective_timezone
        if notification_actions is not None:
            self.notification_actions = notification_actions
        if notification_template_info is not None:
            self.notification_template_info = notification_template_info

    @property
    def notification_action_types(self):
        r"""Gets the notification_action_types of this NotificationConfig.

        **参数解释**： 通知支持的动作类型配置（alarm：触发，ok：恢复）。 **约束限制**： 列表元素取值只能是alarm和ok。 **取值范围**： 列表长度为1到2。 **默认取值**： 不涉及。 

        :return: The notification_action_types of this NotificationConfig.
        :rtype: list[str]
        """
        return self._notification_action_types

    @notification_action_types.setter
    def notification_action_types(self, notification_action_types):
        r"""Sets the notification_action_types of this NotificationConfig.

        **参数解释**： 通知支持的动作类型配置（alarm：触发，ok：恢复）。 **约束限制**： 列表元素取值只能是alarm和ok。 **取值范围**： 列表长度为1到2。 **默认取值**： 不涉及。 

        :param notification_action_types: The notification_action_types of this NotificationConfig.
        :type notification_action_types: list[str]
        """
        self._notification_action_types = notification_action_types

    @property
    def validate_start_time(self):
        r"""Gets the validate_start_time of this NotificationConfig.

        **参数解释**： 通知生效开始时间。 **约束限制**： 必须为时间值格式（00:00-23:59）。 **取值范围**： 时间范围为00:00到23:59。 **默认取值**： 不涉及。 

        :return: The validate_start_time of this NotificationConfig.
        :rtype: str
        """
        return self._validate_start_time

    @validate_start_time.setter
    def validate_start_time(self, validate_start_time):
        r"""Sets the validate_start_time of this NotificationConfig.

        **参数解释**： 通知生效开始时间。 **约束限制**： 必须为时间值格式（00:00-23:59）。 **取值范围**： 时间范围为00:00到23:59。 **默认取值**： 不涉及。 

        :param validate_start_time: The validate_start_time of this NotificationConfig.
        :type validate_start_time: str
        """
        self._validate_start_time = validate_start_time

    @property
    def validate_end_time(self):
        r"""Gets the validate_end_time of this NotificationConfig.

        **参数解释**： 通知生效截止时间。 **约束限制**： 必须为时间值格式（00:00-23:59）。 **取值范围**： 时间范围为00:00到23:59。 **默认取值**： 不涉及。 

        :return: The validate_end_time of this NotificationConfig.
        :rtype: str
        """
        return self._validate_end_time

    @validate_end_time.setter
    def validate_end_time(self, validate_end_time):
        r"""Sets the validate_end_time of this NotificationConfig.

        **参数解释**： 通知生效截止时间。 **约束限制**： 必须为时间值格式（00:00-23:59）。 **取值范围**： 时间范围为00:00到23:59。 **默认取值**： 不涉及。 

        :param validate_end_time: The validate_end_time of this NotificationConfig.
        :type validate_end_time: str
        """
        self._validate_end_time = validate_end_time

    @property
    def effective_timezone(self):
        r"""Gets the effective_timezone of this NotificationConfig.

        **参数解释**： 生效时间时区定义。 **约束限制**： 必须为时区格式。 **取值范围**： 不涉及。 **默认取值**： 不涉及。 

        :return: The effective_timezone of this NotificationConfig.
        :rtype: str
        """
        return self._effective_timezone

    @effective_timezone.setter
    def effective_timezone(self, effective_timezone):
        r"""Sets the effective_timezone of this NotificationConfig.

        **参数解释**： 生效时间时区定义。 **约束限制**： 必须为时区格式。 **取值范围**： 不涉及。 **默认取值**： 不涉及。 

        :param effective_timezone: The effective_timezone of this NotificationConfig.
        :type effective_timezone: str
        """
        self._effective_timezone = effective_timezone

    @property
    def notification_actions(self):
        r"""Gets the notification_actions of this NotificationConfig.

        **参数解释**： 通知终端列表。 **约束限制**： 不涉及。 **取值范围**： 列表对象数量为1到20。 **默认取值**： 不涉及。 

        :return: The notification_actions of this NotificationConfig.
        :rtype: list[:class:`huaweicloudsdkces.v2.NotificationAction`]
        """
        return self._notification_actions

    @notification_actions.setter
    def notification_actions(self, notification_actions):
        r"""Sets the notification_actions of this NotificationConfig.

        **参数解释**： 通知终端列表。 **约束限制**： 不涉及。 **取值范围**： 列表对象数量为1到20。 **默认取值**： 不涉及。 

        :param notification_actions: The notification_actions of this NotificationConfig.
        :type notification_actions: list[:class:`huaweicloudsdkces.v2.NotificationAction`]
        """
        self._notification_actions = notification_actions

    @property
    def notification_template_info(self):
        r"""Gets the notification_template_info of this NotificationConfig.

        :return: The notification_template_info of this NotificationConfig.
        :rtype: :class:`huaweicloudsdkces.v2.NotificationTemplateInfo`
        """
        return self._notification_template_info

    @notification_template_info.setter
    def notification_template_info(self, notification_template_info):
        r"""Sets the notification_template_info of this NotificationConfig.

        :param notification_template_info: The notification_template_info of this NotificationConfig.
        :type notification_template_info: :class:`huaweicloudsdkces.v2.NotificationTemplateInfo`
        """
        self._notification_template_info = notification_template_info

    def to_dict(self):
        result = {}

        for attr, _ in self.openapi_types.items():
            value = getattr(self, attr)
            if isinstance(value, list):
                result[attr] = list(map(
                    lambda x: x.to_dict() if hasattr(x, "to_dict") else x,
                    value
                ))
            elif hasattr(value, "to_dict"):
                result[attr] = value.to_dict()
            elif isinstance(value, dict):
                result[attr] = dict(map(
                    lambda item: (item[0], item[1].to_dict())
                    if hasattr(item[1], "to_dict") else item,
                    value.items()
                ))
            else:
                if attr in self.sensitive_list:
                    result[attr] = "****"
                else:
                    result[attr] = value

        return result

    def to_str(self):
        """Returns the string representation of the model"""
        import simplejson as json
        return json.dumps(sanitize_for_serialization(self), ensure_ascii=False)

    def __repr__(self):
        """For `print`"""
        return self.to_str()

    def __eq__(self, other):
        """Returns true if both objects are equal"""
        if not isinstance(other, NotificationConfig):
            return False

        return self.__dict__ == other.__dict__

    def __ne__(self, other):
        """Returns true if both objects are not equal"""
        return not self == other
