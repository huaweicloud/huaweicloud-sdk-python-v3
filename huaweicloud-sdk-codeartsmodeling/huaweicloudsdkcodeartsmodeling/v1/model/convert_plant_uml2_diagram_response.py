# coding: utf-8

from huaweicloudsdkcore.sdk_response import SdkResponse
from huaweicloudsdkcore.utils.http_utils import sanitize_for_serialization


class ConvertPlantUml2DiagramResponse(SdkResponse):

    """
    Attributes:
      openapi_types (dict): The key is attribute name
                            and the value is attribute type.
      attribute_map (dict): The key is attribute name
                            and the value is json key in definition.
    """
    sensitive_list = []

    openapi_types = {
        'status': 'str',
        'totals': 'int',
        'content': 'object',
        'exception_data': 'str',
        'type': 'str',
        'error_code': 'str',
        'exception_system': 'str'
    }

    attribute_map = {
        'status': 'status',
        'totals': 'totals',
        'content': 'content',
        'exception_data': 'exceptionData',
        'type': 'type',
        'error_code': 'errorCode',
        'exception_system': 'exceptionSystem'
    }

    def __init__(self, status=None, totals=None, content=None, exception_data=None, type=None, error_code=None, exception_system=None):
        r"""ConvertPlantUml2DiagramResponse

        The model defined in huaweicloud sdk

        :param status: 接口返回的状态信息
        :type status: str
        :param totals: 对象的总条数
        :type totals: int
        :param content: 返回的数据
        :type content: object
        :param exception_data: 异常信息
        :type exception_data: str
        :param type: 区分对象类型
        :type type: str
        :param error_code: 错误码
        :type error_code: str
        :param exception_system: 系统运行异常信息
        :type exception_system: str
        """
        
        super().__init__()

        self._status = None
        self._totals = None
        self._content = None
        self._exception_data = None
        self._type = None
        self._error_code = None
        self._exception_system = None
        self.discriminator = None

        if status is not None:
            self.status = status
        if totals is not None:
            self.totals = totals
        if content is not None:
            self.content = content
        if exception_data is not None:
            self.exception_data = exception_data
        if type is not None:
            self.type = type
        if error_code is not None:
            self.error_code = error_code
        if exception_system is not None:
            self.exception_system = exception_system

    @property
    def status(self):
        r"""Gets the status of this ConvertPlantUml2DiagramResponse.

        接口返回的状态信息

        :return: The status of this ConvertPlantUml2DiagramResponse.
        :rtype: str
        """
        return self._status

    @status.setter
    def status(self, status):
        r"""Sets the status of this ConvertPlantUml2DiagramResponse.

        接口返回的状态信息

        :param status: The status of this ConvertPlantUml2DiagramResponse.
        :type status: str
        """
        self._status = status

    @property
    def totals(self):
        r"""Gets the totals of this ConvertPlantUml2DiagramResponse.

        对象的总条数

        :return: The totals of this ConvertPlantUml2DiagramResponse.
        :rtype: int
        """
        return self._totals

    @totals.setter
    def totals(self, totals):
        r"""Sets the totals of this ConvertPlantUml2DiagramResponse.

        对象的总条数

        :param totals: The totals of this ConvertPlantUml2DiagramResponse.
        :type totals: int
        """
        self._totals = totals

    @property
    def content(self):
        r"""Gets the content of this ConvertPlantUml2DiagramResponse.

        返回的数据

        :return: The content of this ConvertPlantUml2DiagramResponse.
        :rtype: object
        """
        return self._content

    @content.setter
    def content(self, content):
        r"""Sets the content of this ConvertPlantUml2DiagramResponse.

        返回的数据

        :param content: The content of this ConvertPlantUml2DiagramResponse.
        :type content: object
        """
        self._content = content

    @property
    def exception_data(self):
        r"""Gets the exception_data of this ConvertPlantUml2DiagramResponse.

        异常信息

        :return: The exception_data of this ConvertPlantUml2DiagramResponse.
        :rtype: str
        """
        return self._exception_data

    @exception_data.setter
    def exception_data(self, exception_data):
        r"""Sets the exception_data of this ConvertPlantUml2DiagramResponse.

        异常信息

        :param exception_data: The exception_data of this ConvertPlantUml2DiagramResponse.
        :type exception_data: str
        """
        self._exception_data = exception_data

    @property
    def type(self):
        r"""Gets the type of this ConvertPlantUml2DiagramResponse.

        区分对象类型

        :return: The type of this ConvertPlantUml2DiagramResponse.
        :rtype: str
        """
        return self._type

    @type.setter
    def type(self, type):
        r"""Sets the type of this ConvertPlantUml2DiagramResponse.

        区分对象类型

        :param type: The type of this ConvertPlantUml2DiagramResponse.
        :type type: str
        """
        self._type = type

    @property
    def error_code(self):
        r"""Gets the error_code of this ConvertPlantUml2DiagramResponse.

        错误码

        :return: The error_code of this ConvertPlantUml2DiagramResponse.
        :rtype: str
        """
        return self._error_code

    @error_code.setter
    def error_code(self, error_code):
        r"""Sets the error_code of this ConvertPlantUml2DiagramResponse.

        错误码

        :param error_code: The error_code of this ConvertPlantUml2DiagramResponse.
        :type error_code: str
        """
        self._error_code = error_code

    @property
    def exception_system(self):
        r"""Gets the exception_system of this ConvertPlantUml2DiagramResponse.

        系统运行异常信息

        :return: The exception_system of this ConvertPlantUml2DiagramResponse.
        :rtype: str
        """
        return self._exception_system

    @exception_system.setter
    def exception_system(self, exception_system):
        r"""Sets the exception_system of this ConvertPlantUml2DiagramResponse.

        系统运行异常信息

        :param exception_system: The exception_system of this ConvertPlantUml2DiagramResponse.
        :type exception_system: str
        """
        self._exception_system = exception_system

    def to_dict(self):
        import warnings
        warnings.warn("ConvertPlantUml2DiagramResponse.to_dict() is deprecated and no longer maintained, "
                      "use to_json_object() to get the response content.", DeprecationWarning)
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
        if not isinstance(other, ConvertPlantUml2DiagramResponse):
            return False

        return self.__dict__ == other.__dict__

    def __ne__(self, other):
        """Returns true if both objects are not equal"""
        return not self == other
