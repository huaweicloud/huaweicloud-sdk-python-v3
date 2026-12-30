# coding: utf-8

from huaweicloudsdkcore.utils.http_utils import sanitize_for_serialization


class ListBackupJobsRequest:

    """
    Attributes:
      openapi_types (dict): The key is attribute name
                            and the value is attribute type.
      attribute_map (dict): The key is attribute name
                            and the value is json key in definition.
    """
    sensitive_list = []

    openapi_types = {
        'cluster_id': 'str',
        'x_language': 'str',
        'limit': 'int',
        'offset': 'int',
        'job_type': 'str',
        'keyword': 'str',
        'sort_key': 'str',
        'sort_dir': 'str'
    }

    attribute_map = {
        'cluster_id': 'cluster_id',
        'x_language': 'X-Language',
        'limit': 'limit',
        'offset': 'offset',
        'job_type': 'job_type',
        'keyword': 'keyword',
        'sort_key': 'sort_key',
        'sort_dir': 'sort_dir'
    }

    def __init__(self, cluster_id=None, x_language=None, limit=None, offset=None, job_type=None, keyword=None, sort_key=None, sort_dir=None):
        r"""ListBackupJobsRequest

        The model defined in huaweicloud sdk

        :param cluster_id: **参数解释**：集群ID。获取方法，请参见[获取集群ID](cloudtable_api_0016.html)。 **约束限制**：不涉及 **取值范围**：只能由英文字母、数字以及“-”组成，且长度为1-64个字符。 **默认取值**：不涉及
        :type cluster_id: str
        :param x_language: **参数解释**：语言类型。 **约束限制**：不涉及 **取值范围**： - zh-cn：中文 - en-us：英文  **默认取值**：en-us。
        :type x_language: str
        :param limit: **参数解释**：每页返回的数据条数，用于分页控制。 **约束限制**：不涉及 **取值范围**：1到100之间（含1和100）的整数。 **默认取值**：10。
        :type limit: int
        :param offset: **参数解释**：分页偏移量，从0开始。 **约束限制**：不涉及 **取值范围**：大于等于0。 **默认取值**：0。
        :type offset: int
        :param job_type: **参数解释**：备份任务类型。 **约束限制**：不涉及 **取值范围**： - SCHEDULED：定时备份任务 - ONE_TIME：即时备份任务  **默认取值**：不涉及
        :type job_type: str
        :param keyword: **参数解释**：关键字搜索，支持按名称或任务ID进行模糊匹配，不传则返回所有符合条件的记录。 **约束限制**：不涉及 **取值范围**：长度为1-255个字符。 **默认取值**：不涉及
        :type keyword: str
        :param sort_key: **参数解释**：排序字段。 **约束限制**：不涉及 **取值范围**： - create_time：创建时间 - update_time：更新时间  **默认取值**：create_time。
        :type sort_key: str
        :param sort_dir: **参数解释**：排序方向。 **约束限制**：不涉及 **取值范围**： - asc：升序 - desc：降序  **默认取值**：desc。
        :type sort_dir: str
        """
        
        

        self._cluster_id = None
        self._x_language = None
        self._limit = None
        self._offset = None
        self._job_type = None
        self._keyword = None
        self._sort_key = None
        self._sort_dir = None
        self.discriminator = None

        self.cluster_id = cluster_id
        if x_language is not None:
            self.x_language = x_language
        if limit is not None:
            self.limit = limit
        if offset is not None:
            self.offset = offset
        if job_type is not None:
            self.job_type = job_type
        if keyword is not None:
            self.keyword = keyword
        if sort_key is not None:
            self.sort_key = sort_key
        if sort_dir is not None:
            self.sort_dir = sort_dir

    @property
    def cluster_id(self):
        r"""Gets the cluster_id of this ListBackupJobsRequest.

        **参数解释**：集群ID。获取方法，请参见[获取集群ID](cloudtable_api_0016.html)。 **约束限制**：不涉及 **取值范围**：只能由英文字母、数字以及“-”组成，且长度为1-64个字符。 **默认取值**：不涉及

        :return: The cluster_id of this ListBackupJobsRequest.
        :rtype: str
        """
        return self._cluster_id

    @cluster_id.setter
    def cluster_id(self, cluster_id):
        r"""Sets the cluster_id of this ListBackupJobsRequest.

        **参数解释**：集群ID。获取方法，请参见[获取集群ID](cloudtable_api_0016.html)。 **约束限制**：不涉及 **取值范围**：只能由英文字母、数字以及“-”组成，且长度为1-64个字符。 **默认取值**：不涉及

        :param cluster_id: The cluster_id of this ListBackupJobsRequest.
        :type cluster_id: str
        """
        self._cluster_id = cluster_id

    @property
    def x_language(self):
        r"""Gets the x_language of this ListBackupJobsRequest.

        **参数解释**：语言类型。 **约束限制**：不涉及 **取值范围**： - zh-cn：中文 - en-us：英文  **默认取值**：en-us。

        :return: The x_language of this ListBackupJobsRequest.
        :rtype: str
        """
        return self._x_language

    @x_language.setter
    def x_language(self, x_language):
        r"""Sets the x_language of this ListBackupJobsRequest.

        **参数解释**：语言类型。 **约束限制**：不涉及 **取值范围**： - zh-cn：中文 - en-us：英文  **默认取值**：en-us。

        :param x_language: The x_language of this ListBackupJobsRequest.
        :type x_language: str
        """
        self._x_language = x_language

    @property
    def limit(self):
        r"""Gets the limit of this ListBackupJobsRequest.

        **参数解释**：每页返回的数据条数，用于分页控制。 **约束限制**：不涉及 **取值范围**：1到100之间（含1和100）的整数。 **默认取值**：10。

        :return: The limit of this ListBackupJobsRequest.
        :rtype: int
        """
        return self._limit

    @limit.setter
    def limit(self, limit):
        r"""Sets the limit of this ListBackupJobsRequest.

        **参数解释**：每页返回的数据条数，用于分页控制。 **约束限制**：不涉及 **取值范围**：1到100之间（含1和100）的整数。 **默认取值**：10。

        :param limit: The limit of this ListBackupJobsRequest.
        :type limit: int
        """
        self._limit = limit

    @property
    def offset(self):
        r"""Gets the offset of this ListBackupJobsRequest.

        **参数解释**：分页偏移量，从0开始。 **约束限制**：不涉及 **取值范围**：大于等于0。 **默认取值**：0。

        :return: The offset of this ListBackupJobsRequest.
        :rtype: int
        """
        return self._offset

    @offset.setter
    def offset(self, offset):
        r"""Sets the offset of this ListBackupJobsRequest.

        **参数解释**：分页偏移量，从0开始。 **约束限制**：不涉及 **取值范围**：大于等于0。 **默认取值**：0。

        :param offset: The offset of this ListBackupJobsRequest.
        :type offset: int
        """
        self._offset = offset

    @property
    def job_type(self):
        r"""Gets the job_type of this ListBackupJobsRequest.

        **参数解释**：备份任务类型。 **约束限制**：不涉及 **取值范围**： - SCHEDULED：定时备份任务 - ONE_TIME：即时备份任务  **默认取值**：不涉及

        :return: The job_type of this ListBackupJobsRequest.
        :rtype: str
        """
        return self._job_type

    @job_type.setter
    def job_type(self, job_type):
        r"""Sets the job_type of this ListBackupJobsRequest.

        **参数解释**：备份任务类型。 **约束限制**：不涉及 **取值范围**： - SCHEDULED：定时备份任务 - ONE_TIME：即时备份任务  **默认取值**：不涉及

        :param job_type: The job_type of this ListBackupJobsRequest.
        :type job_type: str
        """
        self._job_type = job_type

    @property
    def keyword(self):
        r"""Gets the keyword of this ListBackupJobsRequest.

        **参数解释**：关键字搜索，支持按名称或任务ID进行模糊匹配，不传则返回所有符合条件的记录。 **约束限制**：不涉及 **取值范围**：长度为1-255个字符。 **默认取值**：不涉及

        :return: The keyword of this ListBackupJobsRequest.
        :rtype: str
        """
        return self._keyword

    @keyword.setter
    def keyword(self, keyword):
        r"""Sets the keyword of this ListBackupJobsRequest.

        **参数解释**：关键字搜索，支持按名称或任务ID进行模糊匹配，不传则返回所有符合条件的记录。 **约束限制**：不涉及 **取值范围**：长度为1-255个字符。 **默认取值**：不涉及

        :param keyword: The keyword of this ListBackupJobsRequest.
        :type keyword: str
        """
        self._keyword = keyword

    @property
    def sort_key(self):
        r"""Gets the sort_key of this ListBackupJobsRequest.

        **参数解释**：排序字段。 **约束限制**：不涉及 **取值范围**： - create_time：创建时间 - update_time：更新时间  **默认取值**：create_time。

        :return: The sort_key of this ListBackupJobsRequest.
        :rtype: str
        """
        return self._sort_key

    @sort_key.setter
    def sort_key(self, sort_key):
        r"""Sets the sort_key of this ListBackupJobsRequest.

        **参数解释**：排序字段。 **约束限制**：不涉及 **取值范围**： - create_time：创建时间 - update_time：更新时间  **默认取值**：create_time。

        :param sort_key: The sort_key of this ListBackupJobsRequest.
        :type sort_key: str
        """
        self._sort_key = sort_key

    @property
    def sort_dir(self):
        r"""Gets the sort_dir of this ListBackupJobsRequest.

        **参数解释**：排序方向。 **约束限制**：不涉及 **取值范围**： - asc：升序 - desc：降序  **默认取值**：desc。

        :return: The sort_dir of this ListBackupJobsRequest.
        :rtype: str
        """
        return self._sort_dir

    @sort_dir.setter
    def sort_dir(self, sort_dir):
        r"""Sets the sort_dir of this ListBackupJobsRequest.

        **参数解释**：排序方向。 **约束限制**：不涉及 **取值范围**： - asc：升序 - desc：降序  **默认取值**：desc。

        :param sort_dir: The sort_dir of this ListBackupJobsRequest.
        :type sort_dir: str
        """
        self._sort_dir = sort_dir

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
        if not isinstance(other, ListBackupJobsRequest):
            return False

        return self.__dict__ == other.__dict__

    def __ne__(self, other):
        """Returns true if both objects are not equal"""
        return not self == other
