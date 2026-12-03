# coding: utf-8

from huaweicloudsdkcore.sdk_response import SdkResponse
from huaweicloudsdkcore.utils.http_utils import sanitize_for_serialization


class ListAssistAuthConfigsResponse(SdkResponse):

    """
    Attributes:
      openapi_types (dict): The key is attribute name
                            and the value is attribute type.
      attribute_map (dict): The key is attribute name
                            and the value is json key in definition.
    """
    sensitive_list = []

    openapi_types = {
        'configs': 'list[AssistAuthConfigStrategy]',
        'count': 'int'
    }

    attribute_map = {
        'configs': 'configs',
        'count': 'count'
    }

    def __init__(self, configs=None, count=None):
        r"""ListAssistAuthConfigsResponse

        The model defined in huaweicloud sdk

        :param configs: 策略列表，按优先级数字由小到大排序
        :type configs: list[:class:`huaweicloudsdkworkspace.v2.AssistAuthConfigStrategy`]
        :param count: 总数
        :type count: int
        """
        
        super().__init__()

        self._configs = None
        self._count = None
        self.discriminator = None

        if configs is not None:
            self.configs = configs
        if count is not None:
            self.count = count

    @property
    def configs(self):
        r"""Gets the configs of this ListAssistAuthConfigsResponse.

        策略列表，按优先级数字由小到大排序

        :return: The configs of this ListAssistAuthConfigsResponse.
        :rtype: list[:class:`huaweicloudsdkworkspace.v2.AssistAuthConfigStrategy`]
        """
        return self._configs

    @configs.setter
    def configs(self, configs):
        r"""Sets the configs of this ListAssistAuthConfigsResponse.

        策略列表，按优先级数字由小到大排序

        :param configs: The configs of this ListAssistAuthConfigsResponse.
        :type configs: list[:class:`huaweicloudsdkworkspace.v2.AssistAuthConfigStrategy`]
        """
        self._configs = configs

    @property
    def count(self):
        r"""Gets the count of this ListAssistAuthConfigsResponse.

        总数

        :return: The count of this ListAssistAuthConfigsResponse.
        :rtype: int
        """
        return self._count

    @count.setter
    def count(self, count):
        r"""Sets the count of this ListAssistAuthConfigsResponse.

        总数

        :param count: The count of this ListAssistAuthConfigsResponse.
        :type count: int
        """
        self._count = count

    def to_dict(self):
        import warnings
        warnings.warn("ListAssistAuthConfigsResponse.to_dict() is deprecated and no longer maintained, "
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
        if not isinstance(other, ListAssistAuthConfigsResponse):
            return False

        return self.__dict__ == other.__dict__

    def __ne__(self, other):
        """Returns true if both objects are not equal"""
        return not self == other
