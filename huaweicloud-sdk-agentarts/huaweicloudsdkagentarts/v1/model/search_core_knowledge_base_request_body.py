# coding: utf-8

from huaweicloudsdkcore.utils.http_utils import sanitize_for_serialization


class SearchCoreKnowledgeBaseRequestBody:

    """
    Attributes:
      openapi_types (dict): The key is attribute name
                            and the value is attribute type.
      attribute_map (dict): The key is attribute name
                            and the value is json key in definition.
    """
    sensitive_list = []

    openapi_types = {
        'query': 'str',
        'top_k': 'int',
        'min_score': 'float',
        'rerank': 'bool'
    }

    attribute_map = {
        'query': 'query',
        'top_k': 'top_k',
        'min_score': 'min_score',
        'rerank': 'rerank'
    }

    def __init__(self, query=None, top_k=None, min_score=None, rerank=None):
        r"""SearchCoreKnowledgeBaseRequestBody

        The model defined in huaweicloud sdk

        :param query: 检索内容，即用户的问题或查询语句，最小长度：1，最大长度：2048
        :type query: str
        :param top_k: 返回相似度最高的前K个结果，最小值：1，最大值：1000
        :type top_k: int
        :param min_score: 最小相似度分数阈值，低于该阈值的结果不会被返回。在top_k截断后的结果中进行过滤。不传时使用服务端默认值，最小值：0，最大值：1，默认值：0
        :type min_score: float
        :param rerank: 检索是否开启重排序，开启后对召回结果二次排序以提升相关性，会增加API时延。默认false。
        :type rerank: bool
        """
        
        

        self._query = None
        self._top_k = None
        self._min_score = None
        self._rerank = None
        self.discriminator = None

        self.query = query
        if top_k is not None:
            self.top_k = top_k
        if min_score is not None:
            self.min_score = min_score
        if rerank is not None:
            self.rerank = rerank

    @property
    def query(self):
        r"""Gets the query of this SearchCoreKnowledgeBaseRequestBody.

        检索内容，即用户的问题或查询语句，最小长度：1，最大长度：2048

        :return: The query of this SearchCoreKnowledgeBaseRequestBody.
        :rtype: str
        """
        return self._query

    @query.setter
    def query(self, query):
        r"""Sets the query of this SearchCoreKnowledgeBaseRequestBody.

        检索内容，即用户的问题或查询语句，最小长度：1，最大长度：2048

        :param query: The query of this SearchCoreKnowledgeBaseRequestBody.
        :type query: str
        """
        self._query = query

    @property
    def top_k(self):
        r"""Gets the top_k of this SearchCoreKnowledgeBaseRequestBody.

        返回相似度最高的前K个结果，最小值：1，最大值：1000

        :return: The top_k of this SearchCoreKnowledgeBaseRequestBody.
        :rtype: int
        """
        return self._top_k

    @top_k.setter
    def top_k(self, top_k):
        r"""Sets the top_k of this SearchCoreKnowledgeBaseRequestBody.

        返回相似度最高的前K个结果，最小值：1，最大值：1000

        :param top_k: The top_k of this SearchCoreKnowledgeBaseRequestBody.
        :type top_k: int
        """
        self._top_k = top_k

    @property
    def min_score(self):
        r"""Gets the min_score of this SearchCoreKnowledgeBaseRequestBody.

        最小相似度分数阈值，低于该阈值的结果不会被返回。在top_k截断后的结果中进行过滤。不传时使用服务端默认值，最小值：0，最大值：1，默认值：0

        :return: The min_score of this SearchCoreKnowledgeBaseRequestBody.
        :rtype: float
        """
        return self._min_score

    @min_score.setter
    def min_score(self, min_score):
        r"""Sets the min_score of this SearchCoreKnowledgeBaseRequestBody.

        最小相似度分数阈值，低于该阈值的结果不会被返回。在top_k截断后的结果中进行过滤。不传时使用服务端默认值，最小值：0，最大值：1，默认值：0

        :param min_score: The min_score of this SearchCoreKnowledgeBaseRequestBody.
        :type min_score: float
        """
        self._min_score = min_score

    @property
    def rerank(self):
        r"""Gets the rerank of this SearchCoreKnowledgeBaseRequestBody.

        检索是否开启重排序，开启后对召回结果二次排序以提升相关性，会增加API时延。默认false。

        :return: The rerank of this SearchCoreKnowledgeBaseRequestBody.
        :rtype: bool
        """
        return self._rerank

    @rerank.setter
    def rerank(self, rerank):
        r"""Sets the rerank of this SearchCoreKnowledgeBaseRequestBody.

        检索是否开启重排序，开启后对召回结果二次排序以提升相关性，会增加API时延。默认false。

        :param rerank: The rerank of this SearchCoreKnowledgeBaseRequestBody.
        :type rerank: bool
        """
        self._rerank = rerank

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
        if not isinstance(other, SearchCoreKnowledgeBaseRequestBody):
            return False

        return self.__dict__ == other.__dict__

    def __ne__(self, other):
        """Returns true if both objects are not equal"""
        return not self == other
