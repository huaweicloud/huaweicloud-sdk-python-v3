# coding: utf-8

from huaweicloudsdkcore.utils.http_utils import sanitize_for_serialization


class SupplementDay:

    """
    Attributes:
      openapi_types (dict): The key is attribute name
                            and the value is attribute type.
      attribute_map (dict): The key is attribute name
                            and the value is json key in definition.
    """
    sensitive_list = []

    openapi_types = {
        'day': 'int',
        'status': 'str',
        'zone_offset': 'str'
    }

    attribute_map = {
        'day': 'day',
        'status': 'status',
        'zone_offset': 'zone_offset'
    }

    def __init__(self, day=None, status=None, zone_offset=None):
        r"""SupplementDay

        The model defined in huaweicloud sdk

        :param day: **参数解释**： 补数据业务日期，13位毫秒时间戳（当天0点）。 **取值范围**： 13位毫秒时间戳。
        :type day: int
        :param status: **参数解释**： 补数据天状态。 **取值范围**： - SUCCESS：成功 - RUNNING：运行中 - WAITING：等待 - FAIL：失败 - EXCEPTION：运行异常
        :type status: str
        :param zone_offset: **参数解释**： 时区偏移。 **取值范围**： 形如+08:00的时区偏移。
        :type zone_offset: str
        """
        
        

        self._day = None
        self._status = None
        self._zone_offset = None
        self.discriminator = None

        if day is not None:
            self.day = day
        if status is not None:
            self.status = status
        if zone_offset is not None:
            self.zone_offset = zone_offset

    @property
    def day(self):
        r"""Gets the day of this SupplementDay.

        **参数解释**： 补数据业务日期，13位毫秒时间戳（当天0点）。 **取值范围**： 13位毫秒时间戳。

        :return: The day of this SupplementDay.
        :rtype: int
        """
        return self._day

    @day.setter
    def day(self, day):
        r"""Sets the day of this SupplementDay.

        **参数解释**： 补数据业务日期，13位毫秒时间戳（当天0点）。 **取值范围**： 13位毫秒时间戳。

        :param day: The day of this SupplementDay.
        :type day: int
        """
        self._day = day

    @property
    def status(self):
        r"""Gets the status of this SupplementDay.

        **参数解释**： 补数据天状态。 **取值范围**： - SUCCESS：成功 - RUNNING：运行中 - WAITING：等待 - FAIL：失败 - EXCEPTION：运行异常

        :return: The status of this SupplementDay.
        :rtype: str
        """
        return self._status

    @status.setter
    def status(self, status):
        r"""Sets the status of this SupplementDay.

        **参数解释**： 补数据天状态。 **取值范围**： - SUCCESS：成功 - RUNNING：运行中 - WAITING：等待 - FAIL：失败 - EXCEPTION：运行异常

        :param status: The status of this SupplementDay.
        :type status: str
        """
        self._status = status

    @property
    def zone_offset(self):
        r"""Gets the zone_offset of this SupplementDay.

        **参数解释**： 时区偏移。 **取值范围**： 形如+08:00的时区偏移。

        :return: The zone_offset of this SupplementDay.
        :rtype: str
        """
        return self._zone_offset

    @zone_offset.setter
    def zone_offset(self, zone_offset):
        r"""Sets the zone_offset of this SupplementDay.

        **参数解释**： 时区偏移。 **取值范围**： 形如+08:00的时区偏移。

        :param zone_offset: The zone_offset of this SupplementDay.
        :type zone_offset: str
        """
        self._zone_offset = zone_offset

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
        if not isinstance(other, SupplementDay):
            return False

        return self.__dict__ == other.__dict__

    def __ne__(self, other):
        """Returns true if both objects are not equal"""
        return not self == other
