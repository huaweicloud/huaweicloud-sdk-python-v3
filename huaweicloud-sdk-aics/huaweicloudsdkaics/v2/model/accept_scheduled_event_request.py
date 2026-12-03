# coding: utf-8

from huaweicloudsdkcore.utils.http_utils import sanitize_for_serialization


class AcceptScheduledEventRequest:

    """
    Attributes:
      openapi_types (dict): The key is attribute name
                            and the value is attribute type.
      attribute_map (dict): The key is attribute name
                            and the value is json key in definition.
    """
    sensitive_list = []

    openapi_types = {
        'scheduled_event_id': 'str'
    }

    attribute_map = {
        'scheduled_event_id': 'scheduled_event_id'
    }

    def __init__(self, scheduled_event_id=None):
        r"""AcceptScheduledEventRequest

        The model defined in huaweicloud sdk

        :param scheduled_event_id: **参数解释**: 计划事件ID，可以从查询计划事件列表接口的响应中获取。 **约束限制**: 不涉及。 **取值范围**: 不涉及。 **默认取值**: 不涉及。 
        :type scheduled_event_id: str
        """
        
        

        self._scheduled_event_id = None
        self.discriminator = None

        self.scheduled_event_id = scheduled_event_id

    @property
    def scheduled_event_id(self):
        r"""Gets the scheduled_event_id of this AcceptScheduledEventRequest.

        **参数解释**: 计划事件ID，可以从查询计划事件列表接口的响应中获取。 **约束限制**: 不涉及。 **取值范围**: 不涉及。 **默认取值**: 不涉及。 

        :return: The scheduled_event_id of this AcceptScheduledEventRequest.
        :rtype: str
        """
        return self._scheduled_event_id

    @scheduled_event_id.setter
    def scheduled_event_id(self, scheduled_event_id):
        r"""Sets the scheduled_event_id of this AcceptScheduledEventRequest.

        **参数解释**: 计划事件ID，可以从查询计划事件列表接口的响应中获取。 **约束限制**: 不涉及。 **取值范围**: 不涉及。 **默认取值**: 不涉及。 

        :param scheduled_event_id: The scheduled_event_id of this AcceptScheduledEventRequest.
        :type scheduled_event_id: str
        """
        self._scheduled_event_id = scheduled_event_id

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
        if not isinstance(other, AcceptScheduledEventRequest):
            return False

        return self.__dict__ == other.__dict__

    def __ne__(self, other):
        """Returns true if both objects are not equal"""
        return not self == other
