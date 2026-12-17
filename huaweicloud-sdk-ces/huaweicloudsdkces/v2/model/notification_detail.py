# coding: utf-8

from huaweicloudsdkcore.utils.http_utils import sanitize_for_serialization


class NotificationDetail:

    """
    Attributes:
      openapi_types (dict): The key is attribute name
                            and the value is attribute type.
      attribute_map (dict): The key is attribute name
                            and the value is json key in definition.
    """
    sensitive_list = []

    openapi_types = {
        'notification_enabled': 'bool',
        'notification_manner': 'str',
        'notification_policy_ids': 'list[str]',
        'notification_group_config': 'NotificationConfig',
        'topic_subscription_config': 'NotificationConfig'
    }

    attribute_map = {
        'notification_enabled': 'notification_enabled',
        'notification_manner': 'notification_manner',
        'notification_policy_ids': 'notification_policy_ids',
        'notification_group_config': 'notification_group_config',
        'topic_subscription_config': 'topic_subscription_config'
    }

    def __init__(self, notification_enabled=None, notification_manner=None, notification_policy_ids=None, notification_group_config=None, topic_subscription_config=None):
        r"""NotificationDetail

        The model defined in huaweicloud sdk

        :param notification_enabled: **参数解释**： 告警通知开关。 **约束限制**： 不涉及。 **取值范围**： - true：启用 - false：不启用 **默认取值**： 不涉及。 
        :type notification_enabled: bool
        :param notification_manner: **参数解释**： 通知方式。 **约束限制**： 不涉及。 **取值范围**： - NOTIFICATION_POLICY：通知策略 - NOTIFICATION_GROUP：联系组 - TOPIC_SUBSCRIPTION：主题订阅 **默认取值**： 不涉及。 
        :type notification_manner: str
        :param notification_policy_ids: **参数解释**： 通知策略ID列表。 **约束限制**： 当通知方式为通知策略时（NOTIFICATION_POLICY），该字段不能为空。 **取值范围**： 列表长度为0到20。 **默认取值**： 不涉及。 
        :type notification_policy_ids: list[str]
        :param notification_group_config: 
        :type notification_group_config: :class:`huaweicloudsdkces.v2.NotificationConfig`
        :param topic_subscription_config: 
        :type topic_subscription_config: :class:`huaweicloudsdkces.v2.NotificationConfig`
        """
        
        

        self._notification_enabled = None
        self._notification_manner = None
        self._notification_policy_ids = None
        self._notification_group_config = None
        self._topic_subscription_config = None
        self.discriminator = None

        self.notification_enabled = notification_enabled
        if notification_manner is not None:
            self.notification_manner = notification_manner
        if notification_policy_ids is not None:
            self.notification_policy_ids = notification_policy_ids
        if notification_group_config is not None:
            self.notification_group_config = notification_group_config
        if topic_subscription_config is not None:
            self.topic_subscription_config = topic_subscription_config

    @property
    def notification_enabled(self):
        r"""Gets the notification_enabled of this NotificationDetail.

        **参数解释**： 告警通知开关。 **约束限制**： 不涉及。 **取值范围**： - true：启用 - false：不启用 **默认取值**： 不涉及。 

        :return: The notification_enabled of this NotificationDetail.
        :rtype: bool
        """
        return self._notification_enabled

    @notification_enabled.setter
    def notification_enabled(self, notification_enabled):
        r"""Sets the notification_enabled of this NotificationDetail.

        **参数解释**： 告警通知开关。 **约束限制**： 不涉及。 **取值范围**： - true：启用 - false：不启用 **默认取值**： 不涉及。 

        :param notification_enabled: The notification_enabled of this NotificationDetail.
        :type notification_enabled: bool
        """
        self._notification_enabled = notification_enabled

    @property
    def notification_manner(self):
        r"""Gets the notification_manner of this NotificationDetail.

        **参数解释**： 通知方式。 **约束限制**： 不涉及。 **取值范围**： - NOTIFICATION_POLICY：通知策略 - NOTIFICATION_GROUP：联系组 - TOPIC_SUBSCRIPTION：主题订阅 **默认取值**： 不涉及。 

        :return: The notification_manner of this NotificationDetail.
        :rtype: str
        """
        return self._notification_manner

    @notification_manner.setter
    def notification_manner(self, notification_manner):
        r"""Sets the notification_manner of this NotificationDetail.

        **参数解释**： 通知方式。 **约束限制**： 不涉及。 **取值范围**： - NOTIFICATION_POLICY：通知策略 - NOTIFICATION_GROUP：联系组 - TOPIC_SUBSCRIPTION：主题订阅 **默认取值**： 不涉及。 

        :param notification_manner: The notification_manner of this NotificationDetail.
        :type notification_manner: str
        """
        self._notification_manner = notification_manner

    @property
    def notification_policy_ids(self):
        r"""Gets the notification_policy_ids of this NotificationDetail.

        **参数解释**： 通知策略ID列表。 **约束限制**： 当通知方式为通知策略时（NOTIFICATION_POLICY），该字段不能为空。 **取值范围**： 列表长度为0到20。 **默认取值**： 不涉及。 

        :return: The notification_policy_ids of this NotificationDetail.
        :rtype: list[str]
        """
        return self._notification_policy_ids

    @notification_policy_ids.setter
    def notification_policy_ids(self, notification_policy_ids):
        r"""Sets the notification_policy_ids of this NotificationDetail.

        **参数解释**： 通知策略ID列表。 **约束限制**： 当通知方式为通知策略时（NOTIFICATION_POLICY），该字段不能为空。 **取值范围**： 列表长度为0到20。 **默认取值**： 不涉及。 

        :param notification_policy_ids: The notification_policy_ids of this NotificationDetail.
        :type notification_policy_ids: list[str]
        """
        self._notification_policy_ids = notification_policy_ids

    @property
    def notification_group_config(self):
        r"""Gets the notification_group_config of this NotificationDetail.

        :return: The notification_group_config of this NotificationDetail.
        :rtype: :class:`huaweicloudsdkces.v2.NotificationConfig`
        """
        return self._notification_group_config

    @notification_group_config.setter
    def notification_group_config(self, notification_group_config):
        r"""Sets the notification_group_config of this NotificationDetail.

        :param notification_group_config: The notification_group_config of this NotificationDetail.
        :type notification_group_config: :class:`huaweicloudsdkces.v2.NotificationConfig`
        """
        self._notification_group_config = notification_group_config

    @property
    def topic_subscription_config(self):
        r"""Gets the topic_subscription_config of this NotificationDetail.

        :return: The topic_subscription_config of this NotificationDetail.
        :rtype: :class:`huaweicloudsdkces.v2.NotificationConfig`
        """
        return self._topic_subscription_config

    @topic_subscription_config.setter
    def topic_subscription_config(self, topic_subscription_config):
        r"""Sets the topic_subscription_config of this NotificationDetail.

        :param topic_subscription_config: The topic_subscription_config of this NotificationDetail.
        :type topic_subscription_config: :class:`huaweicloudsdkces.v2.NotificationConfig`
        """
        self._topic_subscription_config = topic_subscription_config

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
        if not isinstance(other, NotificationDetail):
            return False

        return self.__dict__ == other.__dict__

    def __ne__(self, other):
        """Returns true if both objects are not equal"""
        return not self == other
