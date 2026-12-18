# coding: utf-8

from huaweicloudsdkcore.sdk_response import SdkResponse
from huaweicloudsdkcore.utils.http_utils import sanitize_for_serialization


class SearchCoreKnowledgeBaseResponse(SdkResponse):

    """
    Attributes:
      openapi_types (dict): The key is attribute name
                            and the value is attribute type.
      attribute_map (dict): The key is attribute name
                            and the value is json key in definition.
    """
    sensitive_list = []

    openapi_types = {
        'total': 'int',
        'search_result_list': 'list[CoreKnowledgeBaseChatReferenceInfo]'
    }

    attribute_map = {
        'total': 'total',
        'search_result_list': 'search_result_list'
    }

    def __init__(self, total=None, search_result_list=None):
        r"""SearchCoreKnowledgeBaseResponse

        The model defined in huaweicloud sdk

        :param total: 命中结果总数，最小值：0，最大值：65535
        :type total: int
        :param search_result_list: 命中文档列表，数组长度：0 - 1000
        :type search_result_list: list[:class:`huaweicloudsdkagentarts.v1.CoreKnowledgeBaseChatReferenceInfo`]
        """
        
        super().__init__()

        self._total = None
        self._search_result_list = None
        self.discriminator = None

        if total is not None:
            self.total = total
        if search_result_list is not None:
            self.search_result_list = search_result_list

    @property
    def total(self):
        r"""Gets the total of this SearchCoreKnowledgeBaseResponse.

        命中结果总数，最小值：0，最大值：65535

        :return: The total of this SearchCoreKnowledgeBaseResponse.
        :rtype: int
        """
        return self._total

    @total.setter
    def total(self, total):
        r"""Sets the total of this SearchCoreKnowledgeBaseResponse.

        命中结果总数，最小值：0，最大值：65535

        :param total: The total of this SearchCoreKnowledgeBaseResponse.
        :type total: int
        """
        self._total = total

    @property
    def search_result_list(self):
        r"""Gets the search_result_list of this SearchCoreKnowledgeBaseResponse.

        命中文档列表，数组长度：0 - 1000

        :return: The search_result_list of this SearchCoreKnowledgeBaseResponse.
        :rtype: list[:class:`huaweicloudsdkagentarts.v1.CoreKnowledgeBaseChatReferenceInfo`]
        """
        return self._search_result_list

    @search_result_list.setter
    def search_result_list(self, search_result_list):
        r"""Sets the search_result_list of this SearchCoreKnowledgeBaseResponse.

        命中文档列表，数组长度：0 - 1000

        :param search_result_list: The search_result_list of this SearchCoreKnowledgeBaseResponse.
        :type search_result_list: list[:class:`huaweicloudsdkagentarts.v1.CoreKnowledgeBaseChatReferenceInfo`]
        """
        self._search_result_list = search_result_list

    def to_dict(self):
        import warnings
        warnings.warn("SearchCoreKnowledgeBaseResponse.to_dict() is deprecated and no longer maintained, "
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
        if not isinstance(other, SearchCoreKnowledgeBaseResponse):
            return False

        return self.__dict__ == other.__dict__

    def __ne__(self, other):
        """Returns true if both objects are not equal"""
        return not self == other
