# coding: utf-8

from huaweicloudsdkcore.utils.http_utils import sanitize_for_serialization


class UpdateNotificationPolicyConfigRequestBody:

    """
    Attributes:
      openapi_types (dict): The key is attribute name
                            and the value is attribute type.
      attribute_map (dict): The key is attribute name
                            and the value is json key in definition.
    """
    sensitive_list = []

    openapi_types = {
        'alarm_action_enabled': 'bool',
        'notification_policy_ids': 'list[str]'
    }

    attribute_map = {
        'alarm_action_enabled': 'alarm_action_enabled',
        'notification_policy_ids': 'notification_policy_ids'
    }

    def __init__(self, alarm_action_enabled=None, notification_policy_ids=None):
        r"""UpdateNotificationPolicyConfigRequestBody

        The model defined in huaweicloud sdk

        :param alarm_action_enabled: **参数解释**： 是否开启告警通知。 **约束限制**： 不涉及 **取值范围**： - true：开启 - false：关闭 **默认取值**： 不涉及 
        :type alarm_action_enabled: bool
        :param notification_policy_ids: **参数解释**： 通知策略ID列表。 **约束限制**： 通知策略ID不能超过20个。 
        :type notification_policy_ids: list[str]
        """
        
        

        self._alarm_action_enabled = None
        self._notification_policy_ids = None
        self.discriminator = None

        self.alarm_action_enabled = alarm_action_enabled
        self.notification_policy_ids = notification_policy_ids

    @property
    def alarm_action_enabled(self):
        r"""Gets the alarm_action_enabled of this UpdateNotificationPolicyConfigRequestBody.

        **参数解释**： 是否开启告警通知。 **约束限制**： 不涉及 **取值范围**： - true：开启 - false：关闭 **默认取值**： 不涉及 

        :return: The alarm_action_enabled of this UpdateNotificationPolicyConfigRequestBody.
        :rtype: bool
        """
        return self._alarm_action_enabled

    @alarm_action_enabled.setter
    def alarm_action_enabled(self, alarm_action_enabled):
        r"""Sets the alarm_action_enabled of this UpdateNotificationPolicyConfigRequestBody.

        **参数解释**： 是否开启告警通知。 **约束限制**： 不涉及 **取值范围**： - true：开启 - false：关闭 **默认取值**： 不涉及 

        :param alarm_action_enabled: The alarm_action_enabled of this UpdateNotificationPolicyConfigRequestBody.
        :type alarm_action_enabled: bool
        """
        self._alarm_action_enabled = alarm_action_enabled

    @property
    def notification_policy_ids(self):
        r"""Gets the notification_policy_ids of this UpdateNotificationPolicyConfigRequestBody.

        **参数解释**： 通知策略ID列表。 **约束限制**： 通知策略ID不能超过20个。 

        :return: The notification_policy_ids of this UpdateNotificationPolicyConfigRequestBody.
        :rtype: list[str]
        """
        return self._notification_policy_ids

    @notification_policy_ids.setter
    def notification_policy_ids(self, notification_policy_ids):
        r"""Sets the notification_policy_ids of this UpdateNotificationPolicyConfigRequestBody.

        **参数解释**： 通知策略ID列表。 **约束限制**： 通知策略ID不能超过20个。 

        :param notification_policy_ids: The notification_policy_ids of this UpdateNotificationPolicyConfigRequestBody.
        :type notification_policy_ids: list[str]
        """
        self._notification_policy_ids = notification_policy_ids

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
        if not isinstance(other, UpdateNotificationPolicyConfigRequestBody):
            return False

        return self.__dict__ == other.__dict__

    def __ne__(self, other):
        """Returns true if both objects are not equal"""
        return not self == other
