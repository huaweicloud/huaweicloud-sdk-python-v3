# coding: utf-8

from huaweicloudsdkcore.utils.http_utils import sanitize_for_serialization


class GenerateCoreKnowledgeBaseDocUploadAddressRequestBody:

    """
    Attributes:
      openapi_types (dict): The key is attribute name
                            and the value is attribute type.
      attribute_map (dict): The key is attribute name
                            and the value is json key in definition.
    """
    sensitive_list = []

    openapi_types = {
        'doc_name': 'str'
    }

    attribute_map = {
        'doc_name': 'doc_name'
    }

    def __init__(self, doc_name=None):
        r"""GenerateCoreKnowledgeBaseDocUploadAddressRequestBody

        The model defined in huaweicloud sdk

        :param doc_name: 文件名，含扩展名，如 年度报告.pdf，最小长度：1，最大长度：256
        :type doc_name: str
        """
        
        

        self._doc_name = None
        self.discriminator = None

        self.doc_name = doc_name

    @property
    def doc_name(self):
        r"""Gets the doc_name of this GenerateCoreKnowledgeBaseDocUploadAddressRequestBody.

        文件名，含扩展名，如 年度报告.pdf，最小长度：1，最大长度：256

        :return: The doc_name of this GenerateCoreKnowledgeBaseDocUploadAddressRequestBody.
        :rtype: str
        """
        return self._doc_name

    @doc_name.setter
    def doc_name(self, doc_name):
        r"""Sets the doc_name of this GenerateCoreKnowledgeBaseDocUploadAddressRequestBody.

        文件名，含扩展名，如 年度报告.pdf，最小长度：1，最大长度：256

        :param doc_name: The doc_name of this GenerateCoreKnowledgeBaseDocUploadAddressRequestBody.
        :type doc_name: str
        """
        self._doc_name = doc_name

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
        if not isinstance(other, GenerateCoreKnowledgeBaseDocUploadAddressRequestBody):
            return False

        return self.__dict__ == other.__dict__

    def __ne__(self, other):
        """Returns true if both objects are not equal"""
        return not self == other
