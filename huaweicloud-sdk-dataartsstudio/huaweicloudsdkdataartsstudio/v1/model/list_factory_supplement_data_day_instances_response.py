# coding: utf-8

from huaweicloudsdkcore.sdk_response import SdkResponse
from huaweicloudsdkcore.utils.http_utils import sanitize_for_serialization


class ListFactorySupplementDataDayInstancesResponse(SdkResponse):

    """
    Attributes:
      openapi_types (dict): The key is attribute name
                            and the value is attribute type.
      attribute_map (dict): The key is attribute name
                            and the value is json key in definition.
    """
    sensitive_list = []

    openapi_types = {
        'msg': 'str',
        'rows': 'list[SupplementDayInstance]',
        'success': 'bool',
        'total': 'int'
    }

    attribute_map = {
        'msg': 'msg',
        'rows': 'rows',
        'success': 'success',
        'total': 'total'
    }

    def __init__(self, msg=None, rows=None, success=None, total=None):
        r"""ListFactorySupplementDataDayInstancesResponse

        The model defined in huaweicloud sdk

        :param msg: **参数解释**： 查询结果信息，成功时为success。 **取值范围**： 长度为0~512个字符。
        :type msg: str
        :param rows: **参数解释**： 该天的作业实例列表。 **取值范围**： 数组元素个数为0~1000个。
        :type rows: list[:class:`huaweicloudsdkdataartsstudio.v1.SupplementDayInstance`]
        :param success: **参数解释**： 查询是否成功。 **取值范围**： true、false。
        :type success: bool
        :param total: **参数解释**： 该天的作业实例总数。 **取值范围**： 大于等于0的整数。
        :type total: int
        """
        
        super().__init__()

        self._msg = None
        self._rows = None
        self._success = None
        self._total = None
        self.discriminator = None

        if msg is not None:
            self.msg = msg
        if rows is not None:
            self.rows = rows
        if success is not None:
            self.success = success
        if total is not None:
            self.total = total

    @property
    def msg(self):
        r"""Gets the msg of this ListFactorySupplementDataDayInstancesResponse.

        **参数解释**： 查询结果信息，成功时为success。 **取值范围**： 长度为0~512个字符。

        :return: The msg of this ListFactorySupplementDataDayInstancesResponse.
        :rtype: str
        """
        return self._msg

    @msg.setter
    def msg(self, msg):
        r"""Sets the msg of this ListFactorySupplementDataDayInstancesResponse.

        **参数解释**： 查询结果信息，成功时为success。 **取值范围**： 长度为0~512个字符。

        :param msg: The msg of this ListFactorySupplementDataDayInstancesResponse.
        :type msg: str
        """
        self._msg = msg

    @property
    def rows(self):
        r"""Gets the rows of this ListFactorySupplementDataDayInstancesResponse.

        **参数解释**： 该天的作业实例列表。 **取值范围**： 数组元素个数为0~1000个。

        :return: The rows of this ListFactorySupplementDataDayInstancesResponse.
        :rtype: list[:class:`huaweicloudsdkdataartsstudio.v1.SupplementDayInstance`]
        """
        return self._rows

    @rows.setter
    def rows(self, rows):
        r"""Sets the rows of this ListFactorySupplementDataDayInstancesResponse.

        **参数解释**： 该天的作业实例列表。 **取值范围**： 数组元素个数为0~1000个。

        :param rows: The rows of this ListFactorySupplementDataDayInstancesResponse.
        :type rows: list[:class:`huaweicloudsdkdataartsstudio.v1.SupplementDayInstance`]
        """
        self._rows = rows

    @property
    def success(self):
        r"""Gets the success of this ListFactorySupplementDataDayInstancesResponse.

        **参数解释**： 查询是否成功。 **取值范围**： true、false。

        :return: The success of this ListFactorySupplementDataDayInstancesResponse.
        :rtype: bool
        """
        return self._success

    @success.setter
    def success(self, success):
        r"""Sets the success of this ListFactorySupplementDataDayInstancesResponse.

        **参数解释**： 查询是否成功。 **取值范围**： true、false。

        :param success: The success of this ListFactorySupplementDataDayInstancesResponse.
        :type success: bool
        """
        self._success = success

    @property
    def total(self):
        r"""Gets the total of this ListFactorySupplementDataDayInstancesResponse.

        **参数解释**： 该天的作业实例总数。 **取值范围**： 大于等于0的整数。

        :return: The total of this ListFactorySupplementDataDayInstancesResponse.
        :rtype: int
        """
        return self._total

    @total.setter
    def total(self, total):
        r"""Sets the total of this ListFactorySupplementDataDayInstancesResponse.

        **参数解释**： 该天的作业实例总数。 **取值范围**： 大于等于0的整数。

        :param total: The total of this ListFactorySupplementDataDayInstancesResponse.
        :type total: int
        """
        self._total = total

    def to_dict(self):
        import warnings
        warnings.warn("ListFactorySupplementDataDayInstancesResponse.to_dict() is deprecated and no longer maintained, "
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
        if not isinstance(other, ListFactorySupplementDataDayInstancesResponse):
            return False

        return self.__dict__ == other.__dict__

    def __ne__(self, other):
        """Returns true if both objects are not equal"""
        return not self == other
