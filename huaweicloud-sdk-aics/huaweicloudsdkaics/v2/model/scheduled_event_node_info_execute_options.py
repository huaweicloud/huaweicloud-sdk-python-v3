# coding: utf-8

from huaweicloudsdkcore.utils.http_utils import sanitize_for_serialization


class ScheduledEventNodeInfoExecuteOptions:

    """
    Attributes:
      openapi_types (dict): The key is attribute name
                            and the value is attribute type.
      attribute_map (dict): The key is attribute name
                            and the value is json key in definition.
    """
    sensitive_list = []

    openapi_types = {
        'serial_number': 'list[str]'
    }

    attribute_map = {
        'serial_number': 'serial_number'
    }

    def __init__(self, serial_number=None):
        r"""ScheduledEventNodeInfoExecuteOptions

        The model defined in huaweicloud sdk

        :param serial_number: **参数解释**: 本地盘序列号。本地盘换盘（localdisk-recovery）类型的计划事件前提条件是有一个告警，本地盘序列号可以从该告警中获取，当计划事件类型为\&quot;localdisk-recovery\&quot;时，serial_number为必选字段。 **约束限制**: 数组元素个数不超过32个，每个元素长度范围为1~255个字符。 **取值范围**: 不涉及。 
        :type serial_number: list[str]
        """
        
        

        self._serial_number = None
        self.discriminator = None

        if serial_number is not None:
            self.serial_number = serial_number

    @property
    def serial_number(self):
        r"""Gets the serial_number of this ScheduledEventNodeInfoExecuteOptions.

        **参数解释**: 本地盘序列号。本地盘换盘（localdisk-recovery）类型的计划事件前提条件是有一个告警，本地盘序列号可以从该告警中获取，当计划事件类型为\"localdisk-recovery\"时，serial_number为必选字段。 **约束限制**: 数组元素个数不超过32个，每个元素长度范围为1~255个字符。 **取值范围**: 不涉及。 

        :return: The serial_number of this ScheduledEventNodeInfoExecuteOptions.
        :rtype: list[str]
        """
        return self._serial_number

    @serial_number.setter
    def serial_number(self, serial_number):
        r"""Sets the serial_number of this ScheduledEventNodeInfoExecuteOptions.

        **参数解释**: 本地盘序列号。本地盘换盘（localdisk-recovery）类型的计划事件前提条件是有一个告警，本地盘序列号可以从该告警中获取，当计划事件类型为\"localdisk-recovery\"时，serial_number为必选字段。 **约束限制**: 数组元素个数不超过32个，每个元素长度范围为1~255个字符。 **取值范围**: 不涉及。 

        :param serial_number: The serial_number of this ScheduledEventNodeInfoExecuteOptions.
        :type serial_number: list[str]
        """
        self._serial_number = serial_number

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
        if not isinstance(other, ScheduledEventNodeInfoExecuteOptions):
            return False

        return self.__dict__ == other.__dict__

    def __ne__(self, other):
        """Returns true if both objects are not equal"""
        return not self == other
