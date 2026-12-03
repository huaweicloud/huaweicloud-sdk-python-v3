# coding: utf-8

from huaweicloudsdkcore.utils.http_utils import sanitize_for_serialization


class BatchStopProcessResult:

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
        'name': 'str',
        'success': 'bool',
        'message': 'str'
    }

    attribute_map = {
        'pid': 'pid',
        'name': 'name',
        'success': 'success',
        'message': 'message'
    }

    def __init__(self, pid=None, name=None, success=None, message=None):
        r"""BatchStopProcessResult

        The model defined in huaweicloud sdk

        :param pid: 进程ID。
        :type pid: int
        :param name: 进程名称。
        :type name: str
        :param success: 是否终止成功。
        :type success: bool
        :param message: 终止结果描述，成功时为OK，失败时为错误描述。
        :type message: str
        """
        
        

        self._pid = None
        self._name = None
        self._success = None
        self._message = None
        self.discriminator = None

        if pid is not None:
            self.pid = pid
        if name is not None:
            self.name = name
        if success is not None:
            self.success = success
        if message is not None:
            self.message = message

    @property
    def pid(self):
        r"""Gets the pid of this BatchStopProcessResult.

        进程ID。

        :return: The pid of this BatchStopProcessResult.
        :rtype: int
        """
        return self._pid

    @pid.setter
    def pid(self, pid):
        r"""Sets the pid of this BatchStopProcessResult.

        进程ID。

        :param pid: The pid of this BatchStopProcessResult.
        :type pid: int
        """
        self._pid = pid

    @property
    def name(self):
        r"""Gets the name of this BatchStopProcessResult.

        进程名称。

        :return: The name of this BatchStopProcessResult.
        :rtype: str
        """
        return self._name

    @name.setter
    def name(self, name):
        r"""Sets the name of this BatchStopProcessResult.

        进程名称。

        :param name: The name of this BatchStopProcessResult.
        :type name: str
        """
        self._name = name

    @property
    def success(self):
        r"""Gets the success of this BatchStopProcessResult.

        是否终止成功。

        :return: The success of this BatchStopProcessResult.
        :rtype: bool
        """
        return self._success

    @success.setter
    def success(self, success):
        r"""Sets the success of this BatchStopProcessResult.

        是否终止成功。

        :param success: The success of this BatchStopProcessResult.
        :type success: bool
        """
        self._success = success

    @property
    def message(self):
        r"""Gets the message of this BatchStopProcessResult.

        终止结果描述，成功时为OK，失败时为错误描述。

        :return: The message of this BatchStopProcessResult.
        :rtype: str
        """
        return self._message

    @message.setter
    def message(self, message):
        r"""Sets the message of this BatchStopProcessResult.

        终止结果描述，成功时为OK，失败时为错误描述。

        :param message: The message of this BatchStopProcessResult.
        :type message: str
        """
        self._message = message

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
        if not isinstance(other, BatchStopProcessResult):
            return False

        return self.__dict__ == other.__dict__

    def __ne__(self, other):
        """Returns true if both objects are not equal"""
        return not self == other
