# coding: utf-8

from huaweicloudsdkcore.utils.http_utils import sanitize_for_serialization


class BatchStopProcessReqItem:

    """
    Attributes:
      openapi_types (dict): The key is attribute name
                            and the value is attribute type.
      attribute_map (dict): The key is attribute name
                            and the value is json key in definition.
    """
    sensitive_list = []

    openapi_types = {
        'pid': 'int',
        'start_time': 'int'
    }

    attribute_map = {
        'pid': 'pid',
        'start_time': 'start_time'
    }

    def __init__(self, pid=None, start_time=None):
        r"""BatchStopProcessReqItem

        The model defined in huaweicloud sdk

        :param pid: 进程ID。
        :type pid: int
        :param start_time: 进程启动时间，Unix时间戳，单位秒。用于精确定位进程，避免终止错误的进程。
        :type start_time: int
        """
        
        

        self._pid = None
        self._start_time = None
        self.discriminator = None

        self.pid = pid
        self.start_time = start_time

    @property
    def pid(self):
        r"""Gets the pid of this BatchStopProcessReqItem.

        进程ID。

        :return: The pid of this BatchStopProcessReqItem.
        :rtype: int
        """
        return self._pid

    @pid.setter
    def pid(self, pid):
        r"""Sets the pid of this BatchStopProcessReqItem.

        进程ID。

        :param pid: The pid of this BatchStopProcessReqItem.
        :type pid: int
        """
        self._pid = pid

    @property
    def start_time(self):
        r"""Gets the start_time of this BatchStopProcessReqItem.

        进程启动时间，Unix时间戳，单位秒。用于精确定位进程，避免终止错误的进程。

        :return: The start_time of this BatchStopProcessReqItem.
        :rtype: int
        """
        return self._start_time

    @start_time.setter
    def start_time(self, start_time):
        r"""Sets the start_time of this BatchStopProcessReqItem.

        进程启动时间，Unix时间戳，单位秒。用于精确定位进程，避免终止错误的进程。

        :param start_time: The start_time of this BatchStopProcessReqItem.
        :type start_time: int
        """
        self._start_time = start_time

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
        if not isinstance(other, BatchStopProcessReqItem):
            return False

        return self.__dict__ == other.__dict__

    def __ne__(self, other):
        """Returns true if both objects are not equal"""
        return not self == other
